import { useEffect, useState } from "react";
import { getRecentScans, predictPlantDisease } from "./services/api";
import "./App.css";

function App() {
  const [activeTab, setActiveTab] = useState("detect");

  // Upload & prediction states
  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  // Recent scans states
  const [scans, setScans] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [historyError, setHistoryError] = useState("");

  const loadHistory = async () => {
    setHistoryLoading(true);
    setHistoryError("");
    try {
      const data = await getRecentScans(10);
      setScans(data);
    } catch (err) {
      setHistoryError(err.message || "History load nahi ho payi.");
    } finally {
      setHistoryLoading(false);
    }
  };

  useEffect(() => {
    if (activeTab === "history") {
      loadHistory();
    }
  }, [activeTab]);

  const handleFileChange = (e) => {
    const file = e.target.files?.[0];
    setError("");
    setResult(null);

    if (!file) {
      setSelectedFile(null);
      setPreviewUrl("");
      return;
    }

    if (!file.type.startsWith("image/")) {
      setError("Please sirf image file (JPG, PNG, WEBP) select karein.");
      return;
    }

    setSelectedFile(file);
    setPreviewUrl(URL.createObjectURL(file));
  };

  const handleAnalyze = async (e) => {
    e.preventDefault();
    if (!selectedFile) {
      setError("Pehle ek leaf photo select karein.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const data = await predictPlantDisease(selectedFile);
      setResult(data);
    } catch (err) {
      setError(err.message || "Prediction ke dauran error aaya.");
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateStr) => {
    if (!dateStr) return "-";
    const d = new Date(dateStr);
    if (Number.isNaN(d.getTime())) return dateStr;
    return d.toLocaleString("en-IN", {
      day: "2-digit",
      month: "short",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  return (
    <div className="page">
      {/* Simple Top Header */}
      <header className="navbar">
        <div className="nav-inner">
          <div>
            <h1 className="site-title">AgriCare</h1>
            <p className="site-subtitle">Plant Leaf Disease Detection System</p>
          </div>
          <nav className="nav-links">
            <button
              type="button"
              className={activeTab === "detect" ? "tab-btn active" : "tab-btn"}
              onClick={() => setActiveTab("detect")}
            >
              Detect Disease
            </button>
            <button
              type="button"
              className={activeTab === "history" ? "tab-btn active" : "tab-btn"}
              onClick={() => setActiveTab("history")}
            >
              Recent Scans
            </button>
          </nav>
        </div>
      </header>

      <main className="container">
        {activeTab === "detect" && (
          <div>
            {/* Upload Box */}
            <section className="box">
              <h2>Upload Leaf Image</h2>
              {/* <p className="muted-text">
                PlantVillage dataset (38 classes) par trained model se patte ki
                bimari check karein.
              </p> */}

              <form onSubmit={handleAnalyze} className="upload-form">
                <div className="file-box">
                  <input
                    type="file"
                    accept="image/*"
                    onChange={handleFileChange}
                  />
                  {previewUrl && (
                    <div className="preview-wrap">
                      <img
                        src={previewUrl}
                        alt="Selected leaf preview"
                        className="preview-img"
                      />
                      <p className="file-name">{selectedFile?.name}</p>
                    </div>
                  )}
                </div>

                <button
                  type="submit"
                  className="primary-btn"
                  disabled={loading || !selectedFile}
                >
                  {loading ? "Analyzing leaf..." : "Analyze Leaf"}
                </button>
              </form>

              {loading && (
                <p className="info-note">
                  Server model run kar raha hai (agar backend sleep mode me tha
                  toh pehli baar 30-40 second lag sakte hain)...
                </p>
              )}

              {error && <div className="error-box">{error}</div>}
            </section>

            {/* Prediction Result */}
            {result && (
              <section className="box">
                <h2>Diagnosis Result</h2>

                <div className="summary-grid">
                  <div className="summary-item">
                    <span className="label">Crop</span>
                    <strong>{result.crop}</strong>
                  </div>
                  <div className="summary-item">
                    <span className="label">Predicted Condition</span>
                    <strong>{result.disease}</strong>
                  </div>
                  <div className="summary-item">
                    <span className="label">Status</span>
                    <strong>{result.status}</strong>
                  </div>
                  <div className="summary-item">
                    <span className="label">Model Score</span>
                    <strong>{result.model_score}%</strong>
                  </div>
                </div>

                {/* Explainable AI: Original vs Grad-CAM Heatmap */}
                {result.gradcam_image && (
                  <div className="xai-section">
                    <h3>Explainable AI (Grad-CAM Visualization)</h3>
                    <p className="muted-text">
                      Red aur yellow areas dikhate hain ki model ne disease
                      predict karte waqt patte ke kis hisse par sabse zyada
                      focus kiya.
                    </p>
                    <div className="xai-grid">
                      {previewUrl && (
                        <div className="xai-card">
                          <span className="label">Uploaded Leaf Image</span>
                          <img
                            src={previewUrl}
                            alt="Original uploaded leaf"
                            className="xai-img"
                          />
                        </div>
                      )}
                      <div className="xai-card">
                        <span className="label">
                          Model Attention Heatmap (Grad-CAM)
                        </span>
                        <img
                          src={result.gradcam_image}
                          alt="Grad-CAM attention heatmap"
                          className="xai-img"
                        />
                      </div>
                    </div>
                  </div>
                )}

                {result.score_type && (
                  <p className="small-note">Note: {result.score_type}</p>
                )}

                {/* Uncertainty Warning */}
                {result.review_required && (
                  <div className="warning-box">
                    <strong>Manual Review Recommended:</strong> Model ka score
                    kam hai ya multiple diseases close hain. Confirm karne ke
                    liye agricultural expert se salah lein.
                    {result.review_reasons?.length > 0 && (
                      <ul>
                        {result.review_reasons.map((reason, idx) => (
                          <li key={idx}>{reason}</li>
                        ))}
                      </ul>
                    )}
                  </div>
                )}

                {/* Disease Guidance from PostgreSQL */}
                {result.disease_info && (
                  <div className="guidance-section">
                    <h3>Disease Guidance & Management</h3>

                    {result.disease_info.cause && (
                      <p>
                        <strong>Possible Cause:</strong>{" "}
                        {result.disease_info.cause}
                      </p>
                    )}

                    {result.disease_info.favorable_conditions && (
                      <p>
                        <strong>Favorable Conditions:</strong>{" "}
                        {result.disease_info.favorable_conditions}
                      </p>
                    )}

                    {result.disease_info.symptoms?.length > 0 && (
                      <div className="list-block">
                        <strong>Symptoms:</strong>
                        <ul>
                          {result.disease_info.symptoms.map((item, i) => (
                            <li key={i}>{item}</li>
                          ))}
                        </ul>
                      </div>
                    )}

                    {result.disease_info.prevention?.length > 0 && (
                      <div className="list-block">
                        <strong>Prevention:</strong>
                        <ul>
                          {result.disease_info.prevention.map((item, i) => (
                            <li key={i}>{item}</li>
                          ))}
                        </ul>
                      </div>
                    )}

                    {result.disease_info.management?.length > 0 && (
                      <div className="list-block">
                        <strong>Management:</strong>
                        <ul>
                          {result.disease_info.management.map((item, i) => (
                            <li key={i}>{item}</li>
                          ))}
                        </ul>
                      </div>
                    )}

                    {result.disease_info.pesticide_note && (
                      <div className="pesticide-box">
                        <strong>Safety & Pesticide Note:</strong>{" "}
                        {result.disease_info.pesticide_note}
                      </div>
                    )}

                    {result.disease_info.sources?.length > 0 && (
                      <div className="list-block">
                        <strong>Reference Sources:</strong>
                        <ul>
                          {result.disease_info.sources.map((src, i) => (
                            <li key={i}>
                              <a
                                href={src.url}
                                target="_blank"
                                rel="noreferrer"
                              >
                                {src.label || src.url}
                              </a>
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                )}

                {/* Top 3 Predictions Table */}
                {result.top_predictions?.length > 0 && (
                  <div className="table-section">
                    <h3>Top 3 Model Predictions</h3>
                    <table>
                      <thead>
                        <tr>
                          <th>Rank</th>
                          <th>Crop</th>
                          <th>Disease</th>
                          <th>Score</th>
                        </tr>
                      </thead>
                      <tbody>
                        {result.top_predictions.map((item, idx) => (
                          <tr key={idx}>
                            <td>{idx + 1}</td>
                            <td>{item.crop}</td>
                            <td>{item.disease}</td>
                            <td>{item.score}%</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </section>
            )}
          </div>
        )}

        {activeTab === "history" && (
          <section className="box">
            <div className="history-header">
              <h2>Recent Scans (PostgreSQL Database)</h2>
              <button
                type="button"
                className="secondary-btn"
                onClick={loadHistory}
                disabled={historyLoading}
              >
                {historyLoading ? "Refreshing..." : "Refresh"}
              </button>
            </div>

            {historyError && <div className="error-box">{historyError}</div>}

            {!historyLoading && !historyError && scans.length === 0 && (
              <p className="muted-text">Abhi tak koi scan record nahi hai.</p>
            )}

            {scans.length > 0 && (
              <div className="table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Crop</th>
                      <th>Disease</th>
                      <th>Status</th>
                      <th>Score</th>
                      <th>Review</th>
                      <th>Scanned At</th>
                    </tr>
                  </thead>
                  <tbody>
                    {scans.map((scan, idx) => (
                      <tr key={scan.id || idx}>
                        <td>{scan.id ?? idx + 1}</td>
                        <td>{scan.crop}</td>
                        <td>{scan.disease}</td>
                        <td>{scan.status}</td>
                        <td>{scan.model_score}%</td>
                        <td>{scan.review_required ? "Yes" : "No"}</td>
                        <td>
                          {formatDate(scan.created_at || scan.scanned_at)}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        )}
      </main>

      {/* <footer className="footer">
        AgriCare Minor Project — Academic decision-support prototype only.
      </footer> */}
    </div>
  );
}

export default App;

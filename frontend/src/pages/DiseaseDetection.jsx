import { useEffect, useRef, useState } from "react";
import { predictPlantDisease } from "../services/api";

import {
  UploadCloud,
  ImagePlus,
  X,
  ScanSearch,
  Leaf,
  ShieldCheck,
  Info,
  CheckCircle2,
  Camera,
} from "lucide-react";

function DiseaseDetection() {
  const inputRef = useRef(null);

  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState("");
  const [error, setError] = useState("");
  const [isDragging, setIsDragging] = useState(false);
  const [message, setMessage] = useState("");

  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState(null);

  // Release the previous preview URL when it is replaced.
  useEffect(() => {
    if (!previewUrl) return;

    return () => URL.revokeObjectURL(previewUrl);
  }, [previewUrl]);

  // Validate and select an image.
  const handleFile = (file) => {
    if (!file) return;

    setError("");
    setMessage("");
    setResult(null);

    if (!file.type.startsWith("image/")) {
      setError("Please upload a valid image file.");
      return;
    }

    if (file.size > 8 * 1024 * 1024) {
      setError("Image size must be less than 8 MB.");
      return;
    }

    setSelectedFile(file);
    setPreviewUrl(URL.createObjectURL(file));
  };

  // Browse files.
  const handleFileChange = (event) => {
    handleFile(event.target.files[0]);
  };

  // Drag and drop.
  const handleDragOver = (event) => {
    event.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (event) => {
    event.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (event) => {
    event.preventDefault();
    setIsDragging(false);

    const file = event.dataTransfer.files[0];
    handleFile(file);
  };

  // Remove selected image.
  const removeImage = () => {
    setSelectedFile(null);
    setPreviewUrl("");
    setError("");
    setMessage("");

    if (inputRef.current) {
      inputRef.current.value = "";
    }
  };

  // Temporary frontend check.
  // We will replace this with an actual ML API request.
  const handleAnalyze = async () => {
    if (!selectedFile || isAnalyzing) return;

    setIsAnalyzing(true);
    setError("");
    setMessage("");
    setResult(null);

    try {
      const prediction = await predictPlantDisease(selectedFile);

      setResult(prediction);
    } catch (err) {
      setError(err.message || "Something went wrong during prediction.");
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="dashboard detection-page">
      {/* Page heading */}

      <div className="detection-heading">
        <div>
          <span className="welcome-label">AI-POWERED PLANT HEALTH</span>

          <h1>Plant Disease Detection</h1>

          <p>
            Upload a photograph of your plant leaf and let our machine learning
            system identify possible diseases.
          </p>
        </div>

        <div className="detection-heading-icon">
          <ScanSearch size={35} />
        </div>
      </div>

      {/* Information cards */}

      <div className="detection-info-grid">
        <div className="detection-info-card">
          <div className="info-icon green">
            <Leaf size={22} />
          </div>

          <div>
            <strong>38 Categories</strong>
            <p>Initial ML model coverage</p>
          </div>
        </div>

        <div className="detection-info-card">
          <div className="info-icon blue">
            <ShieldCheck size={22} />
          </div>

          <div>
            <strong>AI Assistance</strong>
            <p>Model-based predictions</p>
          </div>
        </div>

        <div className="detection-info-card">
          <div className="info-icon orange">
            <Camera size={22} />
          </div>

          <div>
            <strong>Image Upload</strong>
            <p>JPG, PNG and WEBP</p>
          </div>
        </div>
      </div>

      {/* Main upload section */}

      <div className="detection-layout">
        <section className="upload-card">
          <div className="upload-card-heading">
            <div>
              <h2>Upload plant image</h2>
              <p>Choose a clear photograph of the affected leaf.</p>
            </div>

            <ImagePlus size={25} color="#31834d" />
          </div>

          <input
            ref={inputRef}
            type="file"
            accept="image/jpeg,image/png,image/webp"
            hidden
            onChange={handleFileChange}
          />

          {!previewUrl ? (
            <div
              className={`upload-area ${isDragging ? "dragging" : ""}`}
              onDragOver={handleDragOver}
              onDragLeave={handleDragLeave}
              onDrop={handleDrop}
              onClick={() => inputRef.current?.click()}
              role="button"
              tabIndex={0}
              onKeyDown={(event) => {
                if (event.key === "Enter" || event.key === " ") {
                  event.preventDefault();
                  inputRef.current?.click();
                }
              }}
            >
              <div className="upload-main-icon">
                <UploadCloud size={39} />
              </div>

              <h3>Drag and drop your image here</h3>

              <p>or browse files from your device</p>

              <button
                type="button"
                className="browse-btn"
                onClick={(event) => {
                  event.stopPropagation();
                  inputRef.current?.click();
                }}
              >
                <ImagePlus size={17} />
                Browse Images
              </button>

              <span className="upload-formats">
                JPG, JPEG, PNG or WEBP · Maximum 8 MB
              </span>
            </div>
          ) : (
            <div className="image-preview-container">
              <div className="preview-topbar">
                <span>
                  <CheckCircle2 size={16} color="#27824c" />
                  Image selected successfully
                </span>

                <button
                  className="remove-image-btn"
                  onClick={removeImage}
                  aria-label="Remove selected image"
                >
                  <X size={18} />
                </button>
              </div>

              <img
                src={previewUrl}
                alt="Selected plant leaf"
                className="selected-image"
              />

              <div className="file-details">
                <div>
                  <strong>{selectedFile.name}</strong>
                  <span>
                    {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB
                  </span>
                </div>

                <button
                  className="change-image-btn"
                  onClick={() => inputRef.current?.click()}
                >
                  Change image
                </button>
              </div>
            </div>
          )}

          {error && (
            <div className="upload-error">
              <Info size={17} />
              {error}
            </div>
          )}

          {message && (
            <div className="upload-success">
              <CheckCircle2 size={18} />
              <span>{message}</span>
            </div>
          )}

          <div className="upload-actions">
            <button
              className="analyze-btn"
              disabled={!selectedFile || isAnalyzing}
              onClick={handleAnalyze}
            >
              <ScanSearch size={19} />

              {isAnalyzing ? "Analyzing Plant..." : "Analyze Plant"}
            </button>

            <button
              className="clear-btn"
              onClick={removeImage}
              disabled={!selectedFile}
            >
              Clear
            </button>
          </div>

          <p className="upload-disclaimer">
            Predictions may be uncertain and should be confirmed using crop
            symptoms and local agricultural expertise. Do not apply pesticides
            based only on an AI prediction.
          </p>
          {result && (
            <section className="prediction-result">
              <div className="result-heading">
                <div>
                  <span className="result-label">AI ANALYSIS RESULT</span>

                  <h2>{result.disease}</h2>

                  <p>
                    Crop identified: <strong>{result.crop}</strong>
                  </p>
                </div>

                <div className="result-status">
                  {result.status === "Healthy"
                    ? "🌿 Healthy"
                    : "🔬 Possible Disease"}
                </div>
              </div>

              <div className="prediction-score">
                <span>Top-class model score</span>

                <strong>{result.model_score.toFixed(2)}%</strong>
              </div>

              <div className="prediction-warning">
                <Info size={18} />

                <p>
                  This score is not a calibrated diagnostic probability. Use
                  this result as preliminary guidance, not a confirmed
                  diagnosis.
                </p>
              </div>

              {result.review_required && (
                <div className="prediction-review">
                  <ShieldCheck size={20} />

                  <div>
                    <strong>Further review recommended</strong>

                    {result.review_reasons.map((reason) => (
                      <p key={reason}>• {reason}</p>
                    ))}
                  </div>
                </div>
              )}
              {/* DISEASE INFORMATION */}

              {result.disease_info && (
                <div className="disease-guidance">
                  <div className="guidance-title">
                    <Leaf size={22} />

                    <div>
                      <h3>Understanding the condition</h3>
                      <p>Learn about the predicted plant condition.</p>
                    </div>
                  </div>

                  <div className="guidance-section">
                    <h4>🔬 Possible cause</h4>
                    <p>{result.disease_info.cause}</p>
                  </div>

                  <div className="guidance-section">
                    <h4>⚠️ Common symptoms</h4>

                    <ul>
                      {result.disease_info.symptoms.map((item, index) => (
                        <li key={index}>{item}</li>
                      ))}
                    </ul>
                  </div>

                  <div className="guidance-section">
                    <h4>🌦️ Favourable conditions</h4>
                    <p>{result.disease_info.favorable_conditions}</p>
                  </div>

                  <div className="guidance-section">
                    <h4>🛡️ Prevention</h4>

                    <ul>
                      {result.disease_info.prevention.map((item, index) => (
                        <li key={index}>{item}</li>
                      ))}
                    </ul>
                  </div>

                  <div className="guidance-section">
                    <h4>🌱 Management recommendations</h4>

                    <ul>
                      {result.disease_info.management.map((item, index) => (
                        <li key={index}>{item}</li>
                      ))}
                    </ul>
                  </div>

                  {result.status !== "Healthy" && (
                    <div className="pesticide-guidance">
                      <ShieldCheck size={21} />

                      <div>
                        <h4>Pesticide safety</h4>
                        <p>{result.disease_info.pesticide_note}</p>
                      </div>
                    </div>
                  )}

                  {result.disease_info.sources.length > 0 && (
                    <div className="guidance-sources">
                      <h4>Further reading</h4>

                      {result.disease_info.sources.map((source) => (
                        <a
                          key={source.url}
                          href={source.url}
                          target="_blank"
                          rel="noopener noreferrer"
                        >
                          {source.label}
                        </a>
                      ))}
                    </div>
                  )}
                </div>
              )}

              <div className="prediction-list">
                <h3>Top 3 predictions</h3>

                {result.top_predictions.map((prediction, index) => (
                  <div className="prediction-row" key={prediction.class_name}>
                    <div className="prediction-row-heading">
                      <span>
                        {index + 1}. {prediction.crop} - {prediction.disease}
                      </span>

                      <strong>{prediction.score.toFixed(2)}%</strong>
                    </div>

                    <div className="prediction-track">
                      <div
                        className="prediction-fill"
                        style={{
                          width: `${prediction.score}%`,
                        }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}
        </section>

        {/* Upload guidelines */}

        <aside className="upload-guidelines">
          <div className="guideline-heading">
            <ShieldCheck size={24} />
            <h2>Tips for better results</h2>
          </div>

          <div className="guideline-item">
            <span>01</span>
            <div>
              <strong>Capture clear images</strong>
              <p>
                Make sure the leaf is clearly visible and the photograph is not
                blurry.
              </p>
            </div>
          </div>

          <div className="guideline-item">
            <span>02</span>
            <div>
              <strong>Focus on affected areas</strong>
              <p>
                Include the spots, patches or discoloration on the affected
                leaf.
              </p>
            </div>
          </div>

          <div className="guideline-item">
            <span>03</span>
            <div>
              <strong>Use natural lighting</strong>
              <p>Avoid strong shadows and excessive flash.</p>
            </div>
          </div>

          <div className="guideline-item">
            <span>04</span>
            <div>
              <strong>Photograph one crop at a time</strong>
              <p>
                Avoid mixing different plant species in the same photograph.
              </p>
            </div>
          </div>

          <div className="guideline-note">
            <Info size={19} />
            <p>
              A leaf image alone may not be sufficient for an accurate
              diagnosis. Field conditions and expert examination can also be
              important.
            </p>
          </div>
        </aside>
      </div>
    </div>
  );
}

export default DiseaseDetection;

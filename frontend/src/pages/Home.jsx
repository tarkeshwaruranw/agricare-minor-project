import { useEffect, useState } from "react";

import { History, Clock3, AlertCircle } from "lucide-react";

import { getRecentScans } from "../services/api";

import {
  ScanSearch,
  Leaf,
  ShieldCheck,
  ArrowUpRight,
  CheckCircle2,
  Info,
  Sprout,
} from "lucide-react";

function Home({ onNavigate }) {
  const [recentScans, setRecentScans] = useState([]);

  const [historyLoading, setHistoryLoading] = useState(true);

  const [historyError, setHistoryError] = useState("");

  useEffect(() => {
    let cancelled = false;

    const loadHistory = async () => {
      try {
        const data = await getRecentScans(5);

        if (!cancelled) {
          setRecentScans(data.scans || []);
        }
      } catch (error) {
        if (!cancelled) {
          setHistoryError(error.message);
        }
      } finally {
        if (!cancelled) {
          setHistoryLoading(false);
        }
      }
    };

    loadHistory();

    return () => {
      cancelled = true;
    };
  }, []);

  const features = [
    {
      title: "AI Disease Detection",
      description:
        "Upload a leaf image and get AI-assisted predictions using our trained ResNet18 model.",
      icon: ScanSearch,
      color: "green",
    },
    {
      title: "Disease Information",
      description:
        "Understand possible causes, symptoms, prevention and management recommendations.",
      icon: ShieldCheck,
      color: "blue",
    },
  ];

  return (
    <div className="dashboard">
      {/* WELCOME SECTION */}

      <section className="welcome-section">
        <div>
          <span className="welcome-label">YOUR FARMING COMPANION 🌱</span>

          <h1>
            Grow healthy.
            <br />
            Harvest happily!
          </h1>

          <p>
            Protect your plants with machine-learning-based disease screening
            and practical plant health information.
          </p>

          <button
            className="primary-btn"
            onClick={() => onNavigate("Disease Detection")}
          >
            <ScanSearch size={18} />
            Check Plant Health
            <ArrowUpRight size={17} />
          </button>
        </div>

        <div className="welcome-illustration">
          <div className="sun-decoration"></div>

          <div className="leaf-decoration leaf-one">🌿</div>

          <div className="leaf-decoration leaf-two">🌱</div>

          <div className="plant-emoji">🪴</div>

          <div className="floating-tag">
            <span>🌾</span>

            <div>
              <strong>Grow better</strong>
              <small>Every single day</small>
            </div>
          </div>
        </div>
      </section>

      {/* PLATFORM STATISTICS */}

      <section className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon green">
            <ScanSearch size={23} />
          </div>

          <div>
            <p>Supported Classes</p>
            <h2>38</h2>
            <span>ML classification categories</span>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon blue">
            <Sprout size={23} />
          </div>

          <div>
            <p>Supported Crops</p>
            <h2>14</h2>
            <span>Different crop groups</span>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon orange">
            <ShieldCheck size={23} />
          </div>

          <div>
            <p>ML Architecture</p>
            <h2>ResNet18</h2>
            <span>Trained image classifier</span>
          </div>
        </div>
      </section>

      {/* PLATFORM FEATURES */}

      <section className="section-block">
        <div className="section-heading">
          <div>
            <h2>Explore AgriCare</h2>

            <p>Tools available to help you care for your plants.</p>
          </div>

          <span className="section-tag">AVAILABLE FEATURES</span>
        </div>

        <div className="actions-grid home-actions">
          {features.map((feature) => {
            const Icon = feature.icon;

            return (
              <button
                key={feature.title}
                className="action-card"
                onClick={() => onNavigate("Disease Detection")}
              >
                <div className={`action-icon ${feature.color}`}>
                  <Icon size={25} />
                </div>

                <h3>{feature.title}</h3>

                <p>{feature.description}</p>

                <div className="action-link">
                  Explore now
                  <ArrowUpRight size={16} />
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* HOW IT WORKS */}

      <section className="bottom-grid">
        <div className="content-card">
          <div className="section-heading">
            <div>
              <h2>How to use AgriCare</h2>
              <p>Three simple steps to check plant health.</p>
            </div>
          </div>

          <div className="tip-item">
            <div className="tip-icon water">
              <span>01</span>
            </div>

            <div>
              <strong>Upload a leaf image</strong>
              <p>Select a clear photograph of the affected plant leaf.</p>
            </div>
          </div>

          <div className="tip-item">
            <div className="tip-icon plant">
              <span>02</span>
            </div>

            <div>
              <strong>Get AI predictions</strong>
              <p>
                Our ResNet18 model analyses the image and provides its top three
                predictions.
              </p>
            </div>
          </div>

          <div className="tip-item">
            <div className="tip-icon protection">
              <span>03</span>
            </div>

            <div>
              <strong>Understand the results</strong>
              <p>Review symptoms, prevention and management recommendations.</p>
            </div>
          </div>
        </div>

        {/* IMPORTANT NOTICE */}

        <div className="content-card">
          <div className="section-heading">
            <div>
              <h2>Important information</h2>
              <p>Use AI predictions responsibly.</p>
            </div>

            <Info size={23} color="#d69b42" />
          </div>

          <div className="tip-item">
            <div className="tip-icon protection">
              <ShieldCheck size={20} />
            </div>

            <div>
              <strong>Verify uncertain predictions</strong>
              <p>
                The model's score is not a confirmed diagnostic probability.
              </p>
            </div>
          </div>

          <div className="tip-item">
            <div className="tip-icon water">
              <Info size={20} />
            </div>

            <div>
              <strong>Seek expert confirmation</strong>
              <p>Similar symptoms can occur in different plant diseases.</p>
            </div>
          </div>

          <div className="tip-item">
            <div className="tip-icon plant">
              <CheckCircle2 size={20} />
            </div>

            <div>
              <strong>Follow pesticide labels</strong>
              <p>
                Never select or apply pesticides solely from an AI-generated
                prediction.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* RECENT SCAN HISTORY */}

      <section className="section-block recent-history-section">
        <div className="section-heading">
          <div>
            <h2>Recent Plant Scans</h2>

            <p>Your latest AI-assisted plant health screenings.</p>
          </div>

          <button
            className="text-btn"
            onClick={() => onNavigate("Disease Detection")}
          >
            New Scan <ArrowUpRight size={16} />
          </button>
        </div>

        <div className="history-card">
          {historyLoading ? (
            <div className="history-empty">Loading recent scans...</div>
          ) : historyError ? (
            <div className="history-empty history-error">
              <AlertCircle size={19} />
              {historyError}
            </div>
          ) : recentScans.length === 0 ? (
            <div className="history-empty">
              <History size={30} />

              <strong>No scans yet</strong>

              <p>Upload your first plant image to begin.</p>

              <button
                className="primary-btn"
                onClick={() => onNavigate("Disease Detection")}
              >
                <ScanSearch size={17} />
                Start First Scan
              </button>
            </div>
          ) : (
            <div className="history-list">
              {recentScans.map((scan) => (
                <div className="history-row" key={scan.id}>
                  <div className="history-crop-icon">
                    <Leaf size={21} />
                  </div>

                  <div className="history-details">
                    <strong>
                      {scan.crop} · {scan.disease}
                    </strong>

                    <span>
                      <Clock3 size={12} />

                      {new Date(scan.created_at).toLocaleString()}
                    </span>
                  </div>

                  <div className="history-result">
                    <strong>{Number(scan.model_score).toFixed(2)}%</strong>

                    <span
                      className={
                        scan.review_required ? "review-needed" : "review-normal"
                      }
                    >
                      {scan.review_required
                        ? "Review suggested"
                        : "Screening result"}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        <p className="history-note">
          Demonstration history: scans are currently shared in this demo
          database because user authentication has not been implemented yet.
        </p>
      </section>

      {/* FOOTER */}

      <footer className="dashboard-footer">
        <Leaf size={16} />

        <span>AgriCare</span>

        <span>Smart Plant Health Assistance</span>
      </footer>
    </div>
  );
}

export default Home;

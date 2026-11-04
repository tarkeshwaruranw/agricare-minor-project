import {
  LayoutDashboard,
  ScanSearch,
  Leaf,
  Sprout,
} from "lucide-react";

const navItems = [
  {
    name: "Dashboard",
    icon: LayoutDashboard,
  },
  {
    name: "Disease Detection",
    icon: ScanSearch,
  },
];

function Sidebar({ activePage, onNavigate }) {
  return (
    <aside className="sidebar">

      {/* BRAND */}

      <div className="brand">
        <div className="brand-icon">
          <Leaf size={25} />
        </div>

        <div>
          <h2>AgriCare</h2>
          <span>Smart Farming Assistant</span>
        </div>
      </div>

      {/* NAVIGATION */}

      <div className="sidebar-section">
        <p className="sidebar-heading">MAIN MENU</p>

        <nav className="sidebar-nav">
          {navItems.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.name}
                className={`nav-item ${
                  activePage === item.name ? "active" : ""
                }`}
                onClick={() => onNavigate(item.name)}
              >
                <Icon size={19} />

                <span>{item.name}</span>
              </button>
            );
          })}
        </nav>
      </div>

      {/* SIDEBAR BOTTOM */}

      <div className="sidebar-bottom">

        <div className="help-card">
          <div className="help-icon">
            <Sprout size={23} />
          </div>

          <h3>Growing together</h3>

          <p>
            Identify possible plant diseases and
            discover ways to protect your crops.
          </p>
        </div>

        <div className="sidebar-footer">
          <span className="online-dot"></span>
          AgriCare AI Screening
        </div>

      </div>
    </aside>
  );
}

export default Sidebar;
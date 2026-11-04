import { Leaf } from "lucide-react";

function Topbar({ activePage }) {
  return (
    <header className="topbar">

      <div className="topbar-left">
        <div>
          <p className="breadcrumb">
            AgriCare / {activePage}
          </p>

          <h2>{activePage}</h2>
        </div>
      </div>

      <div className="topbar-right">
        <div className="profile">
          <div className="profile-avatar">
            <Leaf size={21} />
          </div>

          <div className="profile-info">
            <strong>AgriCare</strong>
            <span>Local Demo</span>
          </div>
        </div>
      </div>

    </header>
  );
}

export default Topbar;
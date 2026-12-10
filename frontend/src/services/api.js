const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export const predictPlantDisease = async (file) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/api/predict`, {
    method: "POST",
    body: formData,
  });

  let data;
  try {
    data = await response.json();
  } catch {
    throw new Error("Server se response read nahi ho paya.");
  }

  if (!response.ok) {
    throw new Error(data.detail || "Plant disease prediction fail ho gaya.");
  }

  return data;
};

export const getRecentScans = async (limit = 10) => {
  const response = await fetch(
    `${API_BASE_URL}/api/scans/recent?limit=${limit}`
  );

  let data;
  try {
    data = await response.json();
  } catch {
    throw new Error("Scan history read nahi ho payi.");
  }

  if (!response.ok) {
    throw new Error(data.detail || "Scan history load nahi ho payi.");
  }

  // Backend array bheje ya { scans: [...] } object, dono handle honge
  if (Array.isArray(data)) return data;
  return data.scans || data.items || [];
};
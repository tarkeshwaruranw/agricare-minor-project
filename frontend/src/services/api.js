const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export const predictPlantDisease = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await fetch(
    `${API_BASE_URL}/api/predict`,
    {
      method: "POST",
      body: formData,
    }
  );

  let data;

  try {
    data = await response.json();
  } catch {
    throw new Error("Unable to read the server response.");
  }

  if (!response.ok) {
    throw new Error(
      data.detail || "Plant disease prediction failed."
    );
  }

  return data;
};


export const getRecentScans = async (limit = 5) => {
  const response = await fetch(
    `${API_BASE_URL}/api/scans/recent?limit=${limit}`
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      data.detail || "Unable to retrieve scan history."
    );
  }

  return data;
};
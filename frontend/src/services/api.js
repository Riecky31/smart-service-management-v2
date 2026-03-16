const BASE_URL = "http://127.0.0.1:8000/api";

export async function getResource(endpoint, token = null) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const response = await fetch(`${BASE_URL}${endpoint}`, { headers });
  if (!response.ok) throw new Error("Network response was not ok");
  return response.json();
}

export async function postResource(endpoint, data, token = null) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const response = await fetch(`${BASE_URL}${endpoint}`, {
    method: "POST",
    headers,
    body: JSON.stringify(data),
  });

  if (!response.ok) throw new Error("Network response was not ok");
  return response.json();
}
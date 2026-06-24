import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_URL,
  headers: { "Content-Type": "application/json" },
  timeout: 15000,
});

/**
 * Post hierarchy data to the BFHL endpoint.
 * @param {string[]} data - Array of edge strings like "A->B"
 * @returns {Promise<object>} API response
 */
export async function postBFHL(data) {
  const response = await api.post("/bfhl", { data });
  return response.data;
}

export default api;

import axios from "axios";

const api = axios.create({
  baseURL: "/api", // Adjust if backend runs on different port
});

export const fetchProducts = async (params) => {
  const { data } = await api.get("/products", { params });
  return data;
};

export const searchOutfits = async (vibe) => {
  const { data } = await api.get(`/outfits/search`, { params: { vibe } });
  return data;
};

export const getOutfit = async (id) => {
  const { data } = await api.get(`/outfits/${id}`);
  return data;
};

import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000",
});

export const getPrediction = (data) =>
  API.post("/predict", data);

import React from "react";
import SearchBar from "../components/SearchBar";
import FiltersPanel from "../components/FiltersPanel";

const Home = () => (
  <div className="container mx-auto p-4">
    <h1 className="text-2xl font-bold mb-4">Fashion Outfit Generator</h1>
    <SearchBar />
    <div className="mt-4">
      <FiltersPanel />
    </div>
  </div>
);

export default Home;

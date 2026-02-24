import React from "react";

const SearchBar = () => (
  <div className="w-full flex items-center gap-2">
    <input
      type="text"
      placeholder="Describe your vibe (e.g. minimal, date-night, 90s)"
      className="input input-bordered w-full max-w-xl"
    />
    <button className="btn btn-primary">Search</button>
  </div>
);

export default SearchBar;

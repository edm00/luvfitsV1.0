import React from "react";

const FiltersPanel = () => (
  <div className="p-2 bg-base-200 rounded shadow">
    <h3 className="font-bold mb-2">Filters</h3>
    {/* Add filter controls here */}
    <div className="flex flex-col gap-2">
      <label>
        <span>Store</span>
        <select className="select select-bordered w-full">
          <option>All</option>
          <option>H&M US</option>
          <option>Amazon US</option>
          <option>Nordstrom US</option>
        </select>
      </label>
      <label>
        <span>Category</span>
        <select className="select select-bordered w-full">
          <option>All</option>
          <option>Top</option>
          <option>Bottom</option>
          <option>Accessory</option>
          <option>Shoe</option>
        </select>
      </label>
    </div>
  </div>
);

export default FiltersPanel;

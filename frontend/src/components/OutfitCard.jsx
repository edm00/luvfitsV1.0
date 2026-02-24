import React from "react";

const OutfitCard = ({ outfit }) => (
  <div className="card bg-base-100 shadow-xl p-4">
    <h2 className="font-bold text-lg mb-2">Outfit</h2>
    <div className="grid grid-cols-4 gap-2">
      {Object.entries(outfit).map(([cat, product]) => (
        <div key={cat} className="flex flex-col items-center">
          <img src={product?.image_url} alt={cat} className="w-24 h-24 object-cover rounded" />
          <span className="text-xs mt-1 capitalize">{cat}</span>
        </div>
      ))}
    </div>
  </div>
);

export default OutfitCard;

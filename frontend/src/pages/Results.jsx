import React from "react";
import OutfitCard from "../components/OutfitCard";
import ProductCard from "../components/ProductCard";

const Results = ({ outfit, products }) => (
  <div className="container mx-auto p-4">
    <h2 className="text-xl font-bold mb-4">Your Outfit</h2>
    <OutfitCard outfit={outfit} />
    <h3 className="text-lg font-semibold mt-6 mb-2">Matching Products</h3>
    <div className="grid grid-cols-4 gap-4">
      {products.map((product) => (
        <ProductCard key={product.id} product={product} />
      ))}
    </div>
  </div>
);

export default Results;

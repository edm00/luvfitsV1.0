import React from "react";

const ProductCard = ({ product }) => (
  <div className="card bg-base-100 shadow p-2 flex flex-col items-center">
    <img src={product.image_url} alt={product.title} className="w-20 h-20 object-cover rounded" />
    <div className="text-xs font-semibold mt-1">{product.title}</div>
    <div className="text-xs text-gray-500">{product.brand}</div>
    <div className="text-xs">${product.price} {product.currency}</div>
  </div>
);

export default ProductCard;

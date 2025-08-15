import React from 'react';
import { useNavigate } from 'react-router-dom';

function Client() {
  const navigate = useNavigate();
    const handleLogout = () => {
    localStorage.removeItem("access_token");
    navigate("/"); // Redirection
  };
  return (
<div className="min-h-screen bg-gray-50 flex flex-col items-center justify-center p-6">
  <div className="w-full max-w-md bg-white rounded-xl shadow-lg p-8 text-center">
    <h1 className="text-3xl font-bold text-gray-800 mb-3">Bienvenue !</h1>
    <p className="text-gray-600 mb-8">Que souhaitez-vous faire aujourd'hui ?</p>
    
    <div className="space-y-4">
      <button 
        onClick={() => navigate('/search')}
        className="w-full py-3 px-6 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg transition duration-200 transform hover:-translate-y-1 shadow-md hover:shadow-lg"
      >
        Recherche statique
      </button>
      
      <button 
        onClick={() => navigate('/match')}
       className="w-full py-3 px-6 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg transition duration-200 transform hover:-translate-y-1 shadow-md hover:shadow-lg"
      >
       Matching
      </button>


      <button 
        onClick={handleLogout}
       className="w-full py-3 px-6 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg transition duration-200 transform hover:-translate-y-1 shadow-md hover:shadow-lg"
      >
       Déconnexion
      </button>
    </div>
  </div>
</div>
  );
}

export default Client;
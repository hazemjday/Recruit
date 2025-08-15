import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from 'react-router-dom';

function Subscribe() {
  const [file, setFile] = useState(null);
  const [message, setMessage] = useState("");
  const [experiance, setExperiance] = useState("");
  const [role, setRole] = useState("");
  const [mail, setMail] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const token = localStorage.getItem("token");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setMessage("");
  };

  const handlePost = async (e) => {
    e.preventDefault();
    if (!file) {
      setMessage("Veuillez sélectionner votre CV.");
      return;
    }

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("experiance", experiance);
    formData.append("role", role);
    formData.append("mail", mail);

    try {
      const response = await axios.post("http://localhost:5000/post", formData, {
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "multipart/form-data",
        },
      });


      alert("postule avec succés !");
      navigate("/");
    } catch (error) {
      console.error("Erreur lors de l'upload :", error);
      setMessage("Erreur lors du traitement du fichier.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen justify-center flex flex-col items-center bg-indigo-600 p-4">
      <form
        onSubmit={handlePost}
        className="max-w-md mx-auto mt-1 bg-white p-8 rounded-lg shadow-md"
      >
        <h2 className="text-2xl font-bold mb-4">Postuler</h2>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Expérience (années)"
            value={experiance}
            onChange={(e) => setExperiance(e.target.value)}
            required
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="mail"
            value={mail}
            onChange={(e) => setMail(e.target.value)}
            required
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>


        <div className="mb-4">
          <select
            name="role"
            value={role}
            onChange={(e) => setRole(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
            disabled={loading}
            required
          >
            <option value="user">Technicien</option>
            <option value="recherche">Recherche</option>
            <option value="ingenieur">Ingénieur</option>
          </select>
        </div>

        <input
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          className="mb-4"
          required
        />

        <button
          type="submit"
          className={`w-full py-3 px-6 mt-4 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg transition duration-200 transform hover:-translate-y-1 shadow-md hover:shadow-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 ${
            loading ? "opacity-75" : ""
          }`}
          disabled={loading}
        >
          {loading ? "Envoi en cours..." : "Créer l'utilisateur"}
        </button>

        {message && <p className="mt-4 text-gray-700">{message}</p>}
      </form>
    </div>
  );
}

export default Subscribe;

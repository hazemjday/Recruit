import React, { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function Research() {
  const [work_experience, setWorkExperience] = useState('');
  const [internships, setInternships] = useState('');
  const [certificates, setCertificates] = useState('');
  const [education, setEducation] = useState('');
  const [skills, setSkills] = useState('');
  const [experiance, setExperiance] = useState('');
  const [role, setRole] = useState('');
  const [error, setError] = useState('');
  
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();
  const [results, setResults] = useState([]);

  const handleSearch = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    const token = localStorage.getItem("token");
    try {
      const res = await axios.post(
        'http://localhost:5000/search_cv',
        {
          work_experience,
          internships,
          certificates,
          education,
          skills,
          experiance,
          role
        },
        {
          headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
          }
        }
      );
      setResults(res.data);
    } catch (err) {
      setError(err.response?.data?.msg || "Échec de la connexion");
      setResults([]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen justify-center flex flex-col items-center bg-indigo-600 p-4">
      <form
        onSubmit={handleSearch}
        className="max-w-md mx-auto mt-1 bg-white p-8 rounded-lg shadow-md"
      >
        <h2 className="text-2xl font-bold text-center text-gray-800 mb-6">Chercher</h2>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Work Experience"
            value={work_experience}
            onChange={(e) => setWorkExperience(e.target.value)}
            required
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Internships"
            value={internships}
            onChange={(e) => setInternships(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Certificates"
            value={certificates}
            onChange={(e) => setCertificates(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Education"
            value={education}
            onChange={(e) => setEducation(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Skills"
            value={skills}
            onChange={(e) => setSkills(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="number"
            placeholder="Experiance (en années)"
            value={experiance}
            onChange={(e) => setExperiance(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        <div className="mb-4">
          <input
            type="text"
            placeholder="Role"
            value={role}
            onChange={(e) => setRole(e.target.value)}
            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
          />
        </div>

        {error && (
          <div className="mb-4 text-red-600 text-sm text-center">
            {error}
          </div>
        )}

        <button
          type="submit"
          className="w-full py-3 px-6 bg-indigo-600 hover:bg-indigo-700 text-white font-medium rounded-lg transition duration-200 transform hover:-translate-y-1 shadow-md hover:shadow-lg"
        >
          Rechercher
        </button>
      </form>

      <div className="max-w-md mx-auto mt-6 bg-white p-6 rounded-lg shadow-md w-full">
        {results.length === 0 && !isLoading && (
          <p className="text-center text-gray-600">Aucun résultat.</p>
        )}

        {results.length > 0 && (
          <ul>
            {results.map((item, index) => (
              <li key={index} className="mb-4 border-b border-gray-200 pb-2">
                <p><strong>Email :</strong> {item.email || 'N/A'}</p>
                <p><strong>Role :</strong> {item.role || 'N/A'}</p>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}

export default Research;

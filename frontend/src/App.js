import './App.css';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import LoginForm from './Login';
import Register from './Register';
import Subscribe from './Subscribe';
import Research from './Research';
import Client from './Client';

function App() {
  return (
  <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<LoginForm />} />
          <Route path="/register" element={<Register />} />
          <Route path="/subscribe" element={<Subscribe />} />
          <Route path="/search" element={<Research />} />
          <Route path="/client" element={<Client />} />
          
        </Routes>
      </div>
    </Router>
  );
}

export default App;

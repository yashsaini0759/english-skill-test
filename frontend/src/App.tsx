import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { HomePage } from './pages/HomePage';
import { NewTestPage } from './pages/NewTestPage';
import { TestPage } from './pages/TestPage';
import { ResultPage } from './pages/ResultPage';
import './styles/App.css';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/new-test" element={<NewTestPage />} />
        <Route path="/test/:sessionId" element={<TestPage />} />
        <Route path="/result" element={<ResultPage />} />
      </Routes>
    </Router>
  );
}

export default App;

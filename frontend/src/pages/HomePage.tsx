import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Layout } from '../components/Layout';
import { Play, RotateCcw, History } from 'lucide-react';

export const HomePage: React.FC = () => {
    const navigate = useNavigate();
    const [hasOngoingTest, setHasOngoingTest] = useState(false);
    const [lastSessionId, setLastSessionId] = useState<string | null>(null);

    useEffect(() => {
        const savedSession = localStorage.getItem('currentTestSession');
        if (savedSession) {
            const session = JSON.parse(savedSession);
            if (session.status === 'ongoing') {
                setHasOngoingTest(true);
                setLastSessionId(session.id);
            }
        }
    }, []);

    return (
        <Layout>
            <div className="home-container">
                <section className="hero">
                    <h2>Master Your English Skills</h2>
                    <p>Practice grammar, vocabulary, and para jumbles with AI-generated tests tailored to your syllabus.</p>

                    <div className="action-buttons">
                        <button className="btn-primary" onClick={() => navigate('/new-test')}>
                            <Play size={20} /> Create New Test
                        </button>

                        {hasOngoingTest && (
                            <button className="btn-secondary" onClick={() => navigate(`/test/${lastSessionId}`)}>
                                <RotateCcw size={20} /> Continue Last Test
                            </button>
                        )}
                    </div>
                </section>

                <section className="past-attempts">
                    <h3><History size={20} /> Past Attempts</h3>
                    <p className="empty-state">No past attempts found (Local storage only for now).</p>
                    {/* In a real app, we'd fetch this from the backend */}
                </section>
            </div>
        </Layout>
    );
};

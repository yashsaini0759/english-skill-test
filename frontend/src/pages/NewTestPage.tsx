import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Layout } from '../components/Layout';
import { api } from '../api/client';
import { Loader2 } from 'lucide-react';

export const NewTestPage: React.FC = () => {
    const navigate = useNavigate();
    const [loading, setLoading] = useState(false);
    const [mode, setMode] = useState<'single' | 'all'>('single');
    const [topic, setTopic] = useState<string>('Conditionals');
    const [difficulty, setDifficulty] = useState<'easy' | 'mixed' | 'hard'>('mixed');

    const topics = [
        "Subject-Verb Agreement",
        "Tense",
        "Conditionals",
        "Active & Passive Voice",
        "Error Detection",
        "Indianism",
        "Synonyms",
        "Antonyms",
        "Idioms & Phrases",
        "Prefixes, Suffixes & Roots",
        "Para Jumbles"
    ];

    const handleStartTest = async () => {
        setLoading(true);
        try {
            const questionCount = mode === 'single' ? 25 : 50;
            const session = await api.createTest({
                mode,
                topic: mode === 'single' ? topic : null,
                question_count: questionCount,
                difficulty
            });

            // Initialize local storage state
            localStorage.setItem('currentTestSession', JSON.stringify({
                ...session,
                remainingSeconds: questionCount === 25 ? 20 * 60 : 40 * 60,
                answers: {},
                markedForReview: []
            }));

            navigate(`/test/${session.id}`);
        } catch (error) {
            console.error("Failed to create test:", error);
            alert("Failed to create test. Please check backend connection.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <Layout>
            <div className="new-test-container">
                <h2>Create New Test</h2>

                <div className="form-group">
                    <label>Test Mode</label>
                    <div className="radio-group">
                        <label>
                            <input
                                type="radio"
                                checked={mode === 'single'}
                                onChange={() => setMode('single')}
                            />
                            Single Topic
                        </label>
                        <label>
                            <input
                                type="radio"
                                checked={mode === 'all'}
                                onChange={() => setMode('all')}
                            />
                            All Topics
                        </label>
                    </div>
                </div>

                {mode === 'single' && (
                    <div className="form-group">
                        <label>Select Topic</label>
                        <select value={topic} onChange={(e) => setTopic(e.target.value)}>
                            {topics.map(t => (
                                <option key={t} value={t}>{t}</option>
                            ))}
                        </select>
                    </div>
                )}

                <div className="form-group">
                    <label>Difficulty</label>
                    <div className="radio-group">
                        <label><input type="radio" checked={difficulty === 'easy'} onChange={() => setDifficulty('easy')} /> Easy</label>
                        <label><input type="radio" checked={difficulty === 'mixed'} onChange={() => setDifficulty('mixed')} /> Mixed</label>
                        <label><input type="radio" checked={difficulty === 'hard'} onChange={() => setDifficulty('hard')} /> Hard</label>
                    </div>
                </div>

                <div className="info-box">
                    <p><strong>Questions:</strong> {mode === 'single' ? 25 : 50}</p>
                    <p><strong>Time Limit:</strong> {mode === 'single' ? '20 Minutes' : '40 Minutes'}</p>
                </div>

                <div className="actions">
                    <button className="btn-secondary" onClick={() => navigate('/')}>Back</button>
                    <button className="btn-primary" onClick={handleStartTest} disabled={loading}>
                        {loading ? <><Loader2 className="spin" /> Generating...</> : 'Start Test'}
                    </button>
                </div>
            </div>
        </Layout>
    );
};

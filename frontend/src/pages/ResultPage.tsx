import React, { useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { Layout } from '../components/Layout';
import { QuestionCard } from '../components/QuestionCard';
import type { SubmitTestResponse, TestSession } from '../types';

export const ResultPage: React.FC = () => {
    const location = useLocation();
    const navigate = useNavigate();
    const { result, session, answers } = location.state as {
        result: SubmitTestResponse,
        session: TestSession,
        answers: Record<string, string>
    };

    const [activeTab, setActiveTab] = useState<'overview' | 'review'>('overview');

    if (!result || !session) {
        return <div>No result data found. <button onClick={() => navigate('/')}>Go Home</button></div>;
    }

    return (
        <Layout>
            <div className="result-container">
                <div className="result-header">
                    <h2>Test Results</h2>
                    <div className="score-card">
                        <div className="score-circle">
                            <span className="score">{result.score}</span>
                            <span className="total">/ {result.total}</span>
                        </div>
                        <div className="percentage">
                            {result.percentage.toFixed(1)}%
                        </div>
                        <div className="verdict">
                            {result.percentage >= 80 ? "Excellent!" : result.percentage >= 60 ? "Good Job" : "Needs Practice"}
                        </div>
                    </div>
                </div>

                <div className="tabs">
                    <button
                        className={`tab ${activeTab === 'overview' ? 'active' : ''}`}
                        onClick={() => setActiveTab('overview')}
                    >
                        Overview
                    </button>
                    <button
                        className={`tab ${activeTab === 'review' ? 'active' : ''}`}
                        onClick={() => setActiveTab('review')}
                    >
                        Review Questions
                    </button>
                </div>

                {activeTab === 'overview' && (
                    <div className="overview-content">
                        <h3>Topic Analysis</h3>
                        <p>Detailed analysis coming soon...</p>
                        <button className="btn-primary" onClick={() => navigate('/')}>Back to Home</button>
                    </div>
                )}

                {activeTab === 'review' && (
                    <div className="review-list">
                        {session.questions.map((q, idx) => (
                            <div key={q.id} className="review-item">
                                <QuestionCard
                                    question={q}
                                    questionIndex={idx}
                                    totalQuestions={session.questions.length}
                                    selectedOptionId={answers[q.id]}
                                    onOptionSelect={() => { }}
                                    isReviewMode={true}
                                />
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </Layout>
    );
};

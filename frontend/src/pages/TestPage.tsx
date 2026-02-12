import React, { useEffect, useState, useCallback } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { QuestionCard } from '../components/QuestionCard';
import { Timer } from '../components/Timer';
import { QuestionPalette } from '../components/QuestionPalette';
import { api } from '../api/client';
import type { TestSession } from '../types';
import { ChevronLeft, ChevronRight, Flag } from 'lucide-react';
import '../styles/TestPage.css';

export const TestPage: React.FC = () => {
    const { sessionId } = useParams<{ sessionId: string }>();
    const navigate = useNavigate();

    const [session, setSession] = useState<TestSession | null>(null);
    const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
    const [answers, setAnswers] = useState<Record<string, string>>({});
    const [markedForReview, setMarkedForReview] = useState<Set<string>>(new Set());
    const [remainingSeconds, setRemainingSeconds] = useState(0);
    const [loading, setLoading] = useState(true);

    // Load session
    useEffect(() => {
        const loadSession = async () => {
            const localData = localStorage.getItem('currentTestSession');
            if (localData) {
                const parsed = JSON.parse(localData);
                if (parsed.id === sessionId) {
                    setSession(parsed);
                    setAnswers(parsed.answers || {});
                    setMarkedForReview(new Set(parsed.markedForReview || []));
                    setRemainingSeconds(parsed.remainingSeconds);
                    setLoading(false);
                    return;
                }
            }

            // Fallback to API if not in local storage
            if (sessionId) {
                try {
                    const data = await api.getTest(sessionId);
                    setSession(data);
                    setRemainingSeconds(data.questionCount * (data.mode === 'single' ? 48 : 48));
                    setLoading(false);
                } catch (err) {
                    console.error(err);
                    alert("Failed to load test session");
                    navigate('/');
                }
            }
        };
        loadSession();
    }, [sessionId, navigate]);

    // Save to local storage on changes
    useEffect(() => {
        if (!session) return;

        const stateToSave = {
            ...session,
            answers,
            markedForReview: Array.from(markedForReview),
            remainingSeconds
        };
        localStorage.setItem('currentTestSession', JSON.stringify(stateToSave));
    }, [session, answers, markedForReview, remainingSeconds]);

    const handleTick = useCallback(() => {
        setRemainingSeconds(prev => {
            if (prev <= 1) {
                handleSubmit();
                return 0;
            }
            return prev - 1;
        });
    }, []);

    const handleOptionSelect = (optionId: string) => {
        if (!session) return;
        const questionId = session.questions[currentQuestionIndex].id;
        setAnswers(prev => ({ ...prev, [questionId]: optionId }));
    };

    const toggleReview = () => {
        if (!session) return;
        const questionId = session.questions[currentQuestionIndex].id;
        setMarkedForReview(prev => {
            const next = new Set(prev);
            if (next.has(questionId)) next.delete(questionId);
            else next.add(questionId);
            return next;
        });
    };

    const handleSubmit = async () => {
        if (!session) return;

        const confirmSubmit = window.confirm("Are you sure you want to submit? You cannot change answers after this.");
        if (!confirmSubmit && remainingSeconds > 0) return;

        try {
            const formattedAnswers = Object.entries(answers).map(([qId, optId]) => ({
                questionId: qId,
                selectedOptionId: optId
            }));

            const result = await api.submitTest({
                sessionId: session.id,
                answers: formattedAnswers,
                timeTakenSeconds: (session.mode === 'single' ? 1200 : 2400) - remainingSeconds
            });

            localStorage.removeItem('currentTestSession');
            navigate('/result', { state: { result, session, answers } });
        } catch (err) {
            console.error(err);
            alert("Failed to submit test.");
        }
    };

    if (loading || !session) return <div className="loading">Loading Test...</div>;

    const currentQuestion = session.questions[currentQuestionIndex];

    return (
        <div className="test-page-container">
            <header className="test-header">
                <div className="test-info">
                    <h3>{session.selectedTopic || "All Topics"}</h3>
                    <span>{session.questions.length} Questions</span>
                </div>
                <Timer remainingSeconds={remainingSeconds} onTick={handleTick} />
            </header>

            <div className="test-layout">
                <div className="main-content">
                    <QuestionCard
                        question={currentQuestion}
                        questionIndex={currentQuestionIndex}
                        totalQuestions={session.questions.length}
                        selectedOptionId={answers[currentQuestion.id]}
                        onOptionSelect={handleOptionSelect}
                    />

                    <div className="controls">
                        <div className="controls-left">
                            <button
                                className="btn-nav"
                                onClick={() => setCurrentQuestionIndex(prev => Math.max(0, prev - 1))}
                                disabled={currentQuestionIndex === 0}
                            >
                                <ChevronLeft size={16} /> Previous
                            </button>

                            <button className="btn-review" onClick={toggleReview}>
                                <Flag size={16} fill={markedForReview.has(currentQuestion.id) ? "orange" : "none"} />
                                {markedForReview.has(currentQuestion.id) ? "Unmark Review" : "Mark for Review"}
                            </button>
                        </div>

                        <button
                            className="btn-leave"
                            onClick={() => {
                                if (window.confirm("Do you want to leave the test? Your progress will be saved and you can continue later.")) {
                                    navigate('/');
                                }
                            }}
                        >
                            Leave Test
                        </button>

                        <div className="controls-right">
                            <button
                                className="btn-nav"
                                onClick={() => setCurrentQuestionIndex(prev => Math.min(session.questions.length - 1, prev + 1))}
                                disabled={currentQuestionIndex === session.questions.length - 1}
                            >
                                Next <ChevronRight size={16} />
                            </button>
                        </div>
                    </div>
                </div>

                <aside className="side-panel">
                    <div className="user-info">
                        <span>Student: User</span>
                    </div>
                    <QuestionPalette
                        totalQuestions={session.questions.length}
                        currentQuestionIndex={currentQuestionIndex}
                        answers={answers}
                        markedForReview={markedForReview}
                        questions={session.questions}
                        onQuestionClick={setCurrentQuestionIndex}
                    />
                    <button className="btn-submit" onClick={handleSubmit}>
                        Submit Test
                    </button>
                </aside>
            </div>
        </div>
    );
};

import React from 'react';
import type { Question } from '../types';

interface QuestionCardProps {
    question: Question;
    questionIndex: number;
    totalQuestions: number;
    selectedOptionId?: string;
    onOptionSelect: (optionId: string) => void;
    isReviewMode?: boolean;
}

export const QuestionCard: React.FC<QuestionCardProps> = ({
    question,
    questionIndex,
    totalQuestions,
    selectedOptionId,
    onOptionSelect,
    isReviewMode = false,
}) => {
    return (
        <div className="question-card">
            <div className="question-header">
                <h3>Question {questionIndex + 1} / {totalQuestions}</h3>
                <span className="question-type-badge">{question.topic}</span>
            </div>

            <div className="question-prompt">
                <p>{question.prompt}</p>
            </div>

            <div className="options-list">
                {question.options.map((option) => {
                    let className = "option-item";

                    if (isReviewMode) {
                        if (option.id === question.correctOptionId) {
                            className += " correct";
                        } else if (option.id === selectedOptionId) {
                            className += " incorrect";
                        }
                    } else {
                        if (option.id === selectedOptionId) {
                            className += " selected";
                        }
                    }

                    return (
                        <div
                            key={option.id}
                            className={className}
                            onClick={() => !isReviewMode && onOptionSelect(option.id)}
                        >
                            <span className="option-label">{option.id})</span>
                            <span className="option-text">{option.text}</span>
                        </div>
                    );
                })}
            </div>

            {isReviewMode && question.explanation && (
                <div className="explanation-box">
                    <h4>Explanation:</h4>
                    <p>{question.explanation}</p>
                </div>
            )}
        </div>
    );
};

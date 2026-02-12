import React from 'react';

interface QuestionPaletteProps {
    totalQuestions: number;
    currentQuestionIndex: number;
    answers: Record<string, string>;
    markedForReview: Set<string>;
    questions: { id: string }[];
    onQuestionClick: (index: number) => void;
}

export const QuestionPalette: React.FC<QuestionPaletteProps> = ({
    // totalQuestions, // Unused but kept in interface for props compatibility
    currentQuestionIndex,
    answers,
    markedForReview,
    questions,
    onQuestionClick,
}) => {
    return (
        <div className="question-palette">
            <h4>Questions</h4>
            <div className="palette-grid">
                {questions.map((q, index) => {
                    const isAnswered = !!answers[q.id];
                    const isMarked = markedForReview.has(q.id);
                    const isCurrent = index === currentQuestionIndex;

                    let className = "palette-item";
                    if (isCurrent) className += " current";
                    if (isMarked) className += " marked";
                    else if (isAnswered) className += " answered";
                    else className += " not-attempted";

                    return (
                        <button
                            key={q.id}
                            className={className}
                            onClick={() => onQuestionClick(index)}
                        >
                            {index + 1}
                        </button>
                    );
                })}
            </div>
            <div className="palette-legend">
                <div className="legend-item"><span className="dot answered"></span> Answered</div>
                <div className="legend-item"><span className="dot marked"></span> Review</div>
                <div className="legend-item"><span className="dot not-attempted"></span> Left</div>
            </div>
        </div>
    );
};

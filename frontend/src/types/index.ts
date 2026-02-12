export type QuestionType =
    | "mcq_grammar"
    | "mcq_vocabulary"
    | "idiom_phrase"
    | "para_jumble"
    | "prefix_suffix_root"
    | "indianism";

export interface QuestionOption {
    id: string;
    text: string;
}

export interface Question {
    id: string;
    type: QuestionType;
    topic: string;
    prompt: string;
    options: QuestionOption[];
    correctOptionId: string;
    explanation?: string;
    metadata?: {
        difficulty: "easy" | "medium" | "hard";
        source?: "ai" | "seed";
    };
}

export interface TestSession {
    id: string;
    mode: "single" | "all";
    selectedTopic: string | null;
    questionCount: number;
    createdAt: string;
    questions: Question[];
    status: "ongoing" | "submitted" | "expired";
    score?: number;
    timeTakenSeconds?: number;
    answers?: Record<string, string>; // questionId -> optionId (for local state)
}

export interface CreateTestRequest {
    mode: "single" | "all";
    topic: string | null;
    question_count: number;
    difficulty: "easy" | "mixed" | "hard";
}

export interface SubmitTestRequest {
    sessionId: string;
    answers: { questionId: string; selectedOptionId: string }[];
    timeTakenSeconds: number;
}

export interface SubmitTestResponse {
    sessionId: string;
    score: number;
    total: number;
    percentage: number;
}

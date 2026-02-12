import axios from 'axios';
import type { CreateTestRequest, SubmitTestRequest, SubmitTestResponse, TestSession } from '../types';

const API_URL = 'http://localhost:8000/api/tests';

export const api = {
    createTest: async (data: CreateTestRequest): Promise<TestSession> => {
        const response = await axios.post(`${API_URL}/create`, data);
        return response.data;
    },

    getTest: async (sessionId: string): Promise<TestSession> => {
        const response = await axios.get(`${API_URL}/${sessionId}`);
        return response.data;
    },

    submitTest: async (data: SubmitTestRequest): Promise<SubmitTestResponse> => {
        const response = await axios.post(`${API_URL}/submit`, data);
        return response.data;
    }
};

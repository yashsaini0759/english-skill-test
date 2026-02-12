import React, { useEffect } from 'react';
import { Clock } from 'lucide-react';

interface TimerProps {
    remainingSeconds: number;
    onTick: () => void;
}

export const Timer: React.FC<TimerProps> = ({ remainingSeconds, onTick }) => {
    useEffect(() => {
        if (remainingSeconds <= 0) return;

        const interval = setInterval(() => {
            onTick();
        }, 1000);

        return () => clearInterval(interval);
    }, [remainingSeconds, onTick]);

    const minutes = Math.floor(remainingSeconds / 60);
    const seconds = remainingSeconds % 60;
    const isLowTime = remainingSeconds < 300; // 5 minutes

    return (
        <div className={`timer ${isLowTime ? 'low-time' : ''}`}>
            <Clock size={20} />
            <span>
                {String(minutes).padStart(2, '0')}:{String(seconds).padStart(2, '0')}
            </span>
        </div>
    );
};

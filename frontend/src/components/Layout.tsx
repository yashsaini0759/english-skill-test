import React from 'react';
import { Link } from 'react-router-dom';
import { BookOpen } from 'lucide-react';

interface LayoutProps {
    children: React.ReactNode;
}

export const Layout: React.FC<LayoutProps> = ({ children }) => {
    return (
        <div className="app-container">
            <header className="app-header">
                <div className="logo">
                    <BookOpen size={24} />
                    <Link to="/" style={{ textDecoration: 'none', color: 'inherit' }}>
                        <h1>English Skill Test Lab</h1>
                    </Link>
                </div>
            </header>
            <main className="app-main">
                {children}
            </main>
        </div>
    );
};

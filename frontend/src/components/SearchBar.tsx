import { useState, useEffect } from "react";

interface SearchBarProps {
    onSearch: (term: string) => void;
}

export function SearchBar({ onSearch }: SearchBarProps) {
    const [term, setTerm] = useState("");

    useEffect(() => {
        const handler = setTimeout(() => {
            onSearch(term);
        }, 300); // Debounce 300ms

        return () => clearTimeout(handler);
    }, [term, onSearch]);

    return (
        <div className="relative">
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                <svg className="h-5 w-5 text-slate-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
            </div>
            <input
                type="text"
                value={term}
                onChange={(e) => setTerm(e.target.value)}
                placeholder="Search tasks..."
                className="input-soft !pl-10 !bg-slate-900/30 focus:!bg-slate-900/50 text-sm w-full"
            />
        </div>
    );
}

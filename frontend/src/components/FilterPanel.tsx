import { useState } from "react";

interface FilterPanelProps {
    onFilterChange: (filters: FilterState) => void;
    availableTags: string[];
}

export interface FilterState {
    status?: 'pending' | 'completed' | 'all';
    priority: string[];
    tags: string[];
}

export function FilterPanel({ onFilterChange, availableTags }: FilterPanelProps) {
    const [state, setState] = useState<FilterState>({
        status: 'all',
        priority: [],
        tags: []
    });

    const togglePriority = (p: string) => {
        const newPriorities = state.priority.includes(p)
            ? state.priority.filter(x => x !== p)
            : [...state.priority, p];
        const newState = { ...state, priority: newPriorities };
        setState(newState);
        onFilterChange(newState);
    };

    const toggleTag = (t: string) => {
        const newTags = state.tags.includes(t)
            ? state.tags.filter(x => x !== t)
            : [...state.tags, t];
        const newState = { ...state, tags: newTags };
        setState(newState);
        onFilterChange(newState);
    };

    const setStatus = (s: FilterState['status']) => {
        const newState = { ...state, status: s };
        setState(newState);
        onFilterChange(newState);
    };

    return (
        <div className="space-y-6">
            <div>
                <h4 className="text-xs font-bold text-slate-500 uppercase tracking-widest mb-3">Status</h4>
                <div className="flex gap-2">
                    {['all', 'pending', 'completed'].map((s) => (
                        <button
                            key={s}
                            onClick={() => setStatus(s as any)}
                            className={`px-3 py-1 rounded-lg text-xs font-bold transition-all capitalize ${
                                state.status === s 
                                    ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30' 
                                    : 'bg-slate-800/50 text-slate-500 border border-transparent'
                            }`}
                        >
                            {s}
                        </button>
                    ))}
                </div>
            </div>

            <div>
                <h4 className="text-xs font-bold text-slate-500 uppercase tracking-widest mb-3">Priority</h4>
                <div className="flex flex-wrap gap-2">
                    {['high', 'medium', 'low'].map((p) => (
                        <button
                            key={p}
                            onClick={() => togglePriority(p)}
                            className={`px-3 py-1 rounded-lg text-xs font-bold transition-all capitalize ${
                                state.priority.includes(p) 
                                    ? 'bg-red-500/20 text-red-400 border border-red-500/30' 
                                    : 'bg-slate-800/50 text-slate-500 border border-transparent'
                            }`}
                        >
                            {p}
                        </button>
                    ))}
                </div>
            </div>

            {availableTags.length > 0 && (
                <div>
                    <h4 className="text-xs font-bold text-slate-500 uppercase tracking-widest mb-3">Tags</h4>
                    <div className="flex flex-wrap gap-2">
                        {availableTags.map((t) => (
                            <button
                                key={t}
                                onClick={() => toggleTag(t)}
                                className={`px-3 py-1 rounded-lg text-xs font-bold transition-all ${
                                    state.tags.includes(t) 
                                        ? 'bg-blue-500/20 text-blue-400 border border-blue-500/30' 
                                        : 'bg-slate-800/50 text-slate-500 border border-transparent'
                                }`}
                            >
                                #{t}
                            </button>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}

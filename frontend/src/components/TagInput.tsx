import { useState } from "react";

interface TagInputProps {
    tags: string[];
    onChange: (tags: string[]) => void;
}

export function TagInput({ tags, onChange }: TagInputProps) {
    const [input, setInput] = useState("");

    const handleKeyDown = (e: React.KeyboardEvent) => {
        if (e.key === "Enter") {
            e.preventDefault();
            addTag();
        } else if (e.key === "Backspace" && !input && tags.length > 0) {
            removeTag(tags.length - 1);
        }
    };

    const addTag = () => {
        const tag = input.trim().toLowerCase();
        if (tag && !tags.includes(tag)) {
            onChange([...tags, tag]);
            setInput("");
        }
    };

    const removeTag = (index: number) => {
        onChange(tags.filter((_, i) => i !== index));
    };

    return (
        <div className="flex flex-wrap items-center gap-2 p-2 bg-slate-900/30 rounded-xl border border-slate-700/50 focus-within:border-emerald-500/50 transition-colors">
            {tags.map((tag, index) => (
                <span key={index} className="px-2 py-1 bg-slate-700 text-slate-200 text-xs rounded-lg flex items-center gap-1">
                    #{tag}
                    <button
                        type="button"
                        onClick={() => removeTag(index)}
                        className="hover:text-red-400"
                    >
                        ×
                    </button>
                </span>
            ))}
            <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKeyDown}
                onBlur={addTag}
                placeholder={tags.length === 0 ? "Add tags..." : ""}
                className="bg-transparent outline-none text-sm text-slate-300 placeholder-slate-500 min-w-[80px] flex-1"
            />
        </div>
    );
}

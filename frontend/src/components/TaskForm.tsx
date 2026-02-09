import { useState } from "react";
import { TaskCreate } from "@/lib/types";
import { TagInput } from "./TagInput";

interface TaskFormProps {
    onSubmit: (task: TaskCreate) => Promise<void>;
}

export function TaskForm({ onSubmit }: TaskFormProps) {
    const [title, setTitle] = useState("");
    const [description, setDescription] = useState("");
    const [recurrence, setRecurrence] = useState("");
    const [priority, setPriority] = useState("medium");
    const [dueDate, setDueDate] = useState("");
    const [tags, setTags] = useState<string[]>([]);
    const [loading, setLoading] = useState(false);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (!title.trim()) return;

        setLoading(true);
        try {
            await onSubmit({ 
                title, 
                description,
                priority,
                recurrence_rule: recurrence || undefined,
                due_date: dueDate ? new Date(dueDate).toISOString() : undefined,
                tags
            });
            setTitle("");
            setDescription("");
            setPriority("medium");
            setRecurrence("");
            setDueDate("");
            setTags([]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <form onSubmit={handleSubmit} className="space-y-4">
            <div className="flex flex-col md:flex-row gap-4">
                <div className="flex-1 space-y-4">
                    <input
                        id="title"
                        type="text"
                        value={title}
                        onChange={(e) => setTitle(e.target.value)}
                        placeholder="✨ What needs to be done?"
                        className="input-soft !bg-slate-900/40 focus:!bg-slate-900/60"
                        required
                    />
                    <div className="flex gap-2 flex-wrap">
                        <input
                            type="text"
                            value={description}
                            onChange={(e) => setDescription(e.target.value)}
                            placeholder="📝 Add details (optional)..."
                            className="input-soft !bg-slate-900/30 focus:!bg-slate-900/50 text-sm flex-[2] min-w-[200px]"
                        />
                        <input
                            type="datetime-local"
                            value={dueDate}
                            onChange={(e) => setDueDate(e.target.value)}
                            className="input-soft !bg-slate-900/30 focus:!bg-slate-900/50 text-sm w-40"
                        />
                        <select
                            value={priority}
                            onChange={(e) => setPriority(e.target.value)}
                            className="input-soft !bg-slate-900/30 focus:!bg-slate-900/50 text-sm w-24"
                        >
                            <option value="high">🔴 High</option>
                            <option value="medium">🟡 Med</option>
                            <option value="low">🟢 Low</option>
                        </select>
                        <select
                            value={recurrence}
                            onChange={(e) => setRecurrence(e.target.value)}
                            className="input-soft !bg-slate-900/30 focus:!bg-slate-900/50 text-sm w-32"
                        >
                            <option value="">No Repeat</option>
                            <option value="FREQ=DAILY;INTERVAL=1">Daily</option>
                            <option value="FREQ=WEEKLY;INTERVAL=1">Weekly</option>
                            <option value="FREQ=MONTHLY;INTERVAL=1">Monthly</option>
                        </select>
                    </div>
                    <TagInput tags={tags} onChange={setTags} />
                </div>
                <div className="flex items-start pt-1">
                    <button
                        type="submit"
                        disabled={loading || !title.trim()}
                        className="btn-yummy btn-fresh w-full md:w-auto whitespace-nowrap !py-4 !from-emerald-400 !to-emerald-600 !text-slate-900"
                    >
                        {loading ? "Adding..." : "Add Task 🚀"}
                    </button>
                </div>
            </div>
        </form>
    );
}

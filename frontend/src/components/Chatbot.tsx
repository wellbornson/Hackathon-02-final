'use client';

import { useState, useRef, useEffect } from 'react';
import { api } from '@/lib/api';
import { useSession } from '@/lib/auth-client';

type Message = {
    id: string;
    text: string;
    sender: 'user' | 'bot';
    timestamp: Date;
};

export default function Chatbot() {
    const { data: session } = useSession();
    const [isOpen, setIsOpen] = useState(false);
    const [messages, setMessages] = useState<Message[]>([
        {
            id: '1',
            text: "Hi! I'm your Todo Assistant. You can ask me to add, list, delete, or complete tasks.",
            sender: 'bot',
            timestamp: new Date()
        }
    ]);
    const [input, setInput] = useState('');
    const [isTyping, setIsTyping] = useState(false);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const addMessage = (text: string, sender: 'user' | 'bot') => {
        setMessages(prev => [...prev, {
            id: Math.random().toString(36).substr(2, 9),
            text,
            sender,
            timestamp: new Date()
        }]);
    };

    const handleCommand = async (command: string) => {
        if (!session?.user?.id) {
            addMessage("Please log in to manage your tasks.", 'bot');
            return;
        }

        const userId = session.user.id;
        const lowerCmd = command.toLowerCase().trim();

        try {
            setIsTyping(true);

            // ADD TASK
            const addMatch = lowerCmd.match(/^(?:add|create|new)\s+(?:task\s+)?(.+?)(?:\s+priority\s+(high|medium|low))?(?:\s+tag\s+(\w+))?(?:\s+repeat\s+(daily|weekly|monthly))?$/i);
            if (addMatch) {
                const title = addMatch[1].trim();
                const priority = (addMatch[2] || "medium").toLowerCase();
                const tagName = addMatch[3];
                const repeat = addMatch[4];
                
                let recurrence_rule = undefined;
                if (repeat === 'daily') recurrence_rule = "FREQ=DAILY;INTERVAL=1";
                else if (repeat === 'weekly') recurrence_rule = "FREQ=WEEKLY;INTERVAL=1";
                else if (repeat === 'monthly') recurrence_rule = "FREQ=MONTHLY;INTERVAL=1";

                await api.post(`/api/${userId}/tasks`, {
                    title: title,
                    priority: priority,
                    tags: tagName ? [tagName] : [],
                    recurrence_rule
                });
                addMessage(`✅ Task "${title}" added with ${priority} priority!`, 'bot');
                window.dispatchEvent(new Event('task-updated'));
                return;
            }

            // DELETE TASK
            const deleteMatch = lowerCmd.match(/^(?:delete|remove)\s+(?:task\s+)?(\d+)$/i);
            if (deleteMatch) {
                const taskId = deleteMatch[1];
                await api.delete(`/api/${userId}/tasks/${taskId}`);
                addMessage(`🗑️ Task #${taskId} deleted.`, 'bot');
                window.dispatchEvent(new Event('task-updated'));
                return;
            }

            // COMPLETE TASK
            const completeMatch = lowerCmd.match(/^(?:complete|finish|check|done)\s+(?:task\s+)?(\d+)$/i);
            if (completeMatch) {
                const taskId = completeMatch[1];
                await api.patch(`/api/${userId}/tasks/${taskId}/complete`, { completed: true });
                addMessage(`🎉 Task #${taskId} marked as complete!`, 'bot');
                window.dispatchEvent(new Event('task-updated'));
                return;
            }

            // UPDATE TASK
            const updateMatch = lowerCmd.match(/^(?:update|rename|change)\s+(?:task\s+)?(\d+)\s+(?:to|with)\s+(.+)$/i);
            if (updateMatch) {
                const taskId = updateMatch[1];
                const newTitle = updateMatch[2];
                await api.put(`/api/${userId}/tasks/${taskId}`, { title: newTitle });
                addMessage(`✏️ Task #${taskId} renamed to "${newTitle}".`, 'bot');
                window.dispatchEvent(new Event('task-updated'));
                return;
            }

             // LIST TASKS
            if (lowerCmd.includes('list') || lowerCmd.includes('show')) {
                const res = await api.get(`/api/${userId}/tasks`);
                const tasks = res.data;
                if (tasks.length === 0) {
                    addMessage("You have no tasks currently.", 'bot');
                } else {
                    const taskList = tasks.map((t: any) => 
                        `• [#${t.id}] ${t.title} (${t.completed ? 'Done' : 'Pending'})`
                    ).join('\n');
                    addMessage(`Here are your tasks:\n${taskList}`, 'bot');
                }
                return;
            }

            if (lowerCmd.includes('help')) {
                addMessage(
                    "Commands:\n• Add task [title]\n• Update task [id] to [name]\n• Delete task [id]\n• Complete task [id]\n• List tasks",
                    'bot'
                );
                return;
            }

            addMessage("Try 'help' for commands.", 'bot');

        } catch (error: any) {
            console.error(error);
            addMessage("Error processing command.", 'bot');
        } finally {
            setIsTyping(false);
        }
    };

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        if (!input.trim()) return;
        addMessage(input, 'user');
        handleCommand(input);
        setInput('');
    };

    return (
        <div className="fixed bottom-6 right-6 z-50 flex flex-col items-end pointer-events-none">
            <div className={`pointer-events-auto bg-slate-900/90 backdrop-blur-xl border border-white/10 shadow-2xl rounded-2xl w-80 sm:w-96 flex flex-col transition-all duration-300 origin-bottom-right overflow-hidden ${isOpen ? 'opacity-100 scale-100 mb-4 h-[500px]' : 'opacity-0 scale-95 h-0 mb-0'}`}>
                <div className="bg-gradient-to-r from-emerald-500 to-teal-600 p-4 flex justify-between items-center shadow-lg">
                    <div className="flex items-center gap-2 text-slate-900">
                        <span className="font-black text-lg tracking-tight">AI MUNSHI</span>
                        <span className="text-[10px] bg-slate-900/10 font-bold px-2 py-0.5 rounded-full border border-slate-900/10">BETA</span>
                    </div>
                    <button onClick={() => setIsOpen(false)} className="text-slate-900/60 hover:text-slate-900 transition-colors">
                        <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M6 18L18 6M6 6l12 12" />
                        </svg>
                    </button>
                </div>

                <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-slate-950/30">
                    {messages.map((msg) => (
                        <div key={msg.id} className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
                            <div className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm shadow-xl whitespace-pre-wrap ${msg.sender === 'user' ? 'bg-gradient-to-br from-emerald-500 to-teal-600 text-slate-900 font-bold rounded-br-none' : 'bg-slate-800/80 text-slate-100 border border-white/5 rounded-bl-none'}`}>
                                {msg.text}
                            </div>
                        </div>
                    ))}
                    {isTyping && (
                        <div className="flex justify-start">
                            <div className="bg-slate-800/80 border border-white/5 rounded-2xl rounded-bl-none px-4 py-4 shadow-sm flex gap-1.5">
                                <span className="w-1.5 h-1.5 bg-emerald-400 rounded-full animate-bounce"></span>
                                <span className="w-1.5 h-1.5 bg-emerald-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></span>
                                <span className="w-1.5 h-1.5 bg-emerald-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></span>
                            </div>
                        </div>
                    )}
                    <div ref={messagesEndRef} />
                </div>

                <form onSubmit={handleSubmit} className="p-4 bg-slate-900/50 border-t border-white/5 flex gap-2">
                    <input type="text" value={input} onChange={(e) => setInput(e.target.value)} placeholder="Type a command..." className="flex-1 px-4 py-2.5 bg-slate-950/50 border border-slate-800 focus:border-emerald-500/50 rounded-xl text-sm transition-all outline-none text-slate-200" />
                    <button type="submit" disabled={!input.trim() || isTyping} className="bg-emerald-500 text-slate-900 p-2.5 rounded-xl hover:bg-emerald-400 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-[0_4px_0_#059669] active:translate-y-1 active:shadow-none">
                        <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                        </svg>
                    </button>
                </form>
            </div>

            <button onClick={() => setIsOpen(!isOpen)} className={`pointer-events-auto w-16 h-16 rounded-full shadow-[0_8px_30px_rgb(0,0,0,0.4)] flex items-center justify-center transition-all duration-300 hover:scale-110 active:scale-95 border-4 border-white/5 ${isOpen ? 'bg-red-500/80 -rotate-90' : 'bg-gradient-to-br from-emerald-400 to-teal-500 shadow-[0_6px_0_#059669]'}`}>
                {isOpen ? (
                    <svg className="w-7 h-7 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M6 18L18 6M6 6l12 12" />
                    </svg>
                ) : (
                     <svg className="w-8 h-8 text-slate-900" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2.5} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                    </svg>
                )}
            </button>
        </div>
    );
}
-- Migration: Phase 5 Advanced Features Schema
-- Description: Adds priority, due_date, recurrence to tasks. Creates tags and reminders tables.

-- 1. Add columns to tasks table
ALTER TABLE tasks ADD COLUMN priority VARCHAR(10) NOT NULL DEFAULT 'medium' CHECK (priority IN ('high', 'medium', 'low'));
ALTER TABLE tasks ADD COLUMN due_date TIMESTAMP WITH TIME ZONE NULL;
ALTER TABLE tasks ADD COLUMN recurrence_rule VARCHAR(200) NULL;
ALTER TABLE tasks ADD COLUMN parent_task_id INTEGER NULL REFERENCES tasks(id);

CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_parent_id ON tasks(parent_task_id);

-- 2. Create tags table
CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL, -- Assuming user_id is consistent with tasks table
    name VARCHAR(50) NOT NULL,
    color VARCHAR(7) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, name) -- Name unique per user, case-insensitive handling in app logic or lower() index if needed
);
CREATE INDEX idx_tags_user_id ON tags(user_id);

-- 3. Create task_tags junction table
CREATE TABLE task_tags (
    id SERIAL PRIMARY KEY,
    task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(task_id, tag_id)
);
CREATE INDEX idx_task_tags_task_id ON task_tags(task_id);
CREATE INDEX idx_task_tags_tag_id ON task_tags(tag_id);

-- 4. Create task_reminders table
CREATE TABLE task_reminders (
    id SERIAL PRIMARY KEY,
    task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    remind_at TIMESTAMP WITH TIME ZONE NOT NULL,
    sent BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_task_reminders_task_id ON task_reminders(task_id);
CREATE INDEX idx_task_reminders_remind_at ON task_reminders(remind_at) WHERE sent = FALSE;

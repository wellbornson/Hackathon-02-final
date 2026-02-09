# Specification: Phase V Part A - Advanced Features

## Metadata
- **Phase:** Phase V Part A
- **Status:** Draft
- **Dependencies:** Phase IV (Kubernetes Deployment)

---

## 1. Overview

### 1.1 Purpose
Implement advanced task management features that transform the Todo application from a basic CRUD app into a comprehensive productivity tool. This phase focuses on adding intelligent features (recurring tasks, due dates, priorities, tags) and enhanced user experience (search, filter, sort).

### 1.2 Scope
**In Scope:**
- Recurring tasks with cron-like patterns
- Due dates with time-based reminders
- Priority levels (High, Medium, Low)
- Tags and categories for task organization
- Search functionality across task fields
- Filter by status, priority, tags, due date
- Sort by multiple criteria

**Out of Scope (for Part A):**
- Event-driven architecture with Kafka (Part B)
- Dapr integration (Part B)
- Cloud deployment (Part C)
- Multi-user collaboration features
- File attachments
- Subtasks or task dependencies

### 1.3 Success Criteria
- All advanced features functional in existing UI and chatbot
- No breaking changes to Phase III/IV functionality
- Database migrations execute successfully
- All features tested and documented
- Performance meets Phase IV standards
- Backward compatibility maintained

---

## 2. User Stories

### 2.1 Recurring Tasks
**US-5A-001: Create Recurring Task**
```
As a user
I want to create tasks that repeat on a schedule
So that I don't have to manually recreate routine tasks
```
**Acceptance Criteria:**
- User can specify recurrence pattern (daily, weekly, monthly)
- User can set recurrence interval (every N days/weeks/months)
- User can specify days of week for weekly recurrence
- User can specify day of month for monthly recurrence
- User can set start date for recurrence
- User can optionally set end date or occurrence count
- System auto-generates next occurrence when task completed
- Chatbot understands natural language: "Add weekly team meeting every Monday"

**US-5A-002: Manage Recurring Tasks**
```
As a user
I want to modify or stop recurring tasks
So that I can adjust my routine as needed
```
**Acceptance Criteria:**
- User can edit recurrence pattern without losing history
- User can stop recurrence (no future tasks generated)
- User can delete single occurrence vs. entire series
- User can view all occurrences of recurring task
- Changes apply to future occurrences only
- Chatbot handles: "Stop my weekly meeting recurrence"

---

### 2.2 Due Dates and Reminders
**US-5A-003: Set Due Dates**
```
As a user
I want to set due dates and times for my tasks
So that I know when things need to be completed
```
**Acceptance Criteria:**
- User can set date and time for task due date
- User can set date-only (no time) for flexible deadlines
- Due date displayed in user's timezone
- Overdue tasks visually highlighted
- Tasks sorted by due date by default
- Chatbot understands: "Add task due tomorrow at 3 PM"

**US-5A-004: Receive Reminders**
```
As a user
I want to receive reminders before tasks are due
So that I don't miss important deadlines
```
**Acceptance Criteria:**
- User can set reminder offset (e.g., 1 hour before, 1 day before)
- Multiple reminders per task supported
- Browser notification triggers at reminder time
- Reminder persists if browser closed (checked on next visit)
- User can dismiss or snooze reminders
- Chatbot: "Remind me 30 minutes before the meeting"

---

### 2.3 Priority Management
**US-5A-005: Assign Task Priority**
```
As a user
I want to mark tasks as high, medium, or low priority
So that I can focus on what's most important
```
**Acceptance Criteria:**
- Three priority levels: High, Medium, Low
- Default priority is Medium
- Priority displayed with visual indicator (color/icon)
- Tasks can be sorted by priority
- Chatbot understands: "Add high priority task to finish report"

**US-5A-006: Filter by Priority**
```
As a user
I want to filter tasks by priority level
So that I can see only urgent or important tasks
```
**Acceptance Criteria:**
- Filter shows tasks of selected priority
- Multiple priorities selectable (e.g., High + Medium)
- Filter works with other filters (status, tags)
- Filter state preserved in UI
- Chatbot: "Show me all high priority tasks"

---

### 2.4 Tags and Categories
**US-5A-007: Add Tags to Tasks**
```
As a user
I want to add tags to my tasks
So that I can organize them by project, context, or category
```
**Acceptance Criteria:**
- User can add multiple tags to a task
- Tags are user-defined (no predefined list)
- Tags auto-suggest from existing tags
- Tag names are case-insensitive
- Tags displayed as colored pills/badges
- Maximum 10 tags per task
- Chatbot: "Add work and urgent tags to this task"

**US-5A-008: Filter by Tags**
```
As a user
I want to filter tasks by tags
So that I can see all tasks related to a project or context
```
**Acceptance Criteria:**
- Filter shows tasks with any selected tags (OR logic)
- Option to show tasks with all selected tags (AND logic)
- Tag filter works with other filters
- Tag count displayed next to each tag
- Chatbot: "Show me all tasks tagged with work"

**US-5A-009: Manage Tags**
```
As a user
I want to rename or delete tags
So that I can keep my tag system organized
```
**Acceptance Criteria:**
- User can rename a tag (updates all tasks)
- User can delete a tag (removes from all tasks)
- User can view all tags with task counts
- Bulk tag operations supported
- Chatbot: "Rename tag 'proj1' to 'project-alpha'"

---

### 2.5 Search Functionality
**US-5A-010: Search Tasks**
```
As a user
I want to search my tasks by keyword
So that I can quickly find specific tasks
```
**Acceptance Criteria:**
- Search matches task title and description
- Search is case-insensitive
- Search results highlighted
- Search works with filters (narrow results)
- Empty search shows all tasks
- Minimum 2 characters to trigger search
- Chatbot: "Search for tasks about meeting"

**US-5A-011: Advanced Search**
```
As a user
I want to search with multiple criteria
So that I can find exactly what I'm looking for
```
**Acceptance Criteria:**
- Search supports operators: AND, OR, NOT (optional)
- Search by date range (created, due) - Search within tags
- Search results paginated if many results
- Chatbot: "Find tasks about report created this week"

---

### 2.6 Sort Functionality
**US-5A-012: Sort Tasks**
```
As a user
I want to sort my task list by different criteria
So that I can view tasks in the order most useful to me
```
**Acceptance Criteria:**
- Sort by: Due Date, Priority, Created Date, Title, Status
- Sort direction: Ascending / Descending
- Sort persisted in user session
- Multiple sort criteria supported (e.g., Priority then Due Date)
- Default sort: Due Date (ascending), then Priority (descending)
- Chatbot: "Sort my tasks by priority"

---

## 3. Functional Requirements

### 3.1 Recurring Tasks
**FR-5A-001: Recurrence Pattern Storage**
- Store recurrence pattern in `recurrence_rule` field (string)
- Use RFC 5545 (iCalendar) simplified format
- Examples:
  - Daily: `FREQ=DAILY;INTERVAL=1`
  - Weekly (Mon/Wed/Fri): `FREQ=WEEKLY;INTERVAL=1;BYDAY=MO,WE,FR`
  - Monthly (15th): `FREQ=MONTHLY;INTERVAL=1;BYMONTHDAY=15`
- Validate pattern on input

**FR-5A-002: Next Occurrence Generation**
- When recurring task marked complete, generate next occurrence
- Copy title, description, tags, priority from template
- Calculate next due date based on recurrence rule
- Link occurrences via `parent_task_id` for tracking
- Preserve recurrence rule in new task

**FR-5A-003: Recurrence Termination**
- Support end date: `UNTIL=20261231T235959Z`
- Support occurrence count: `COUNT=10`
- Stop generating when condition met
- User can manually stop recurrence (set rule to NULL)

---

### 3.2 Due Dates and Reminders
**FR-5A-004: Due Date Storage**
- Store as `due_date` field (datetime with timezone)
- Allow NULL for tasks without deadlines
- Support date-only (time = 23:59:59 local)
- Store timezone separately or use UTC

**FR-5A-005: Reminder System**
- Store reminders in separate `task_reminders` table
- Each reminder has: task_id, remind_at (datetime), sent (boolean)
- Support multiple reminders per task
- Background job checks for due reminders every minute
- Mark reminder as sent after notification triggered

**FR-5A-006: Overdue Detection**
- Task is overdue if: `due_date < current_time AND completed = false`
- Overdue tasks visually distinct in UI (red border/text)
- Overdue count displayed in summary
- Chatbot alerts: "You have 3 overdue tasks"

---

### 3.3 Priority Management
**FR-5A-007: Priority Field**
- Add `priority` field to tasks table
- ENUM type: 'high', 'medium', 'low'
- Default value: 'medium'
- NOT NULL constraint
- Index for efficient filtering

**FR-5A-008: Priority Display**
- High: Red badge/icon (⚠️ or 🔴)
- Medium: Yellow/Orange badge (🟡)
- Low: Green/Gray badge (🟢)
- Sort by priority: high > medium > low

---

### 3.4 Tags and Categories
**FR-5A-009: Tag Data Model**
- Create `tags` table: id, name (unique), color (optional), user_id
- Create `task_tags` junction table: task_id, tag_id
- Many-to-many relationship
- User-scoped tags (user_id foreign key)

**FR-5A-010: Tag Operations**
- Create tag if not exists when adding to task
- Case-insensitive tag matching (lowercase before compare)
- Auto-suggest existing tags on input
- Remove unused tags (optional cleanup job)

**FR-5A-011: Tag Validation**
- Tag name: 1-50 characters
- Alphanumeric + hyphen + underscore only
- No duplicate tags per user
- Maximum 10 tags per task

---

### 3.5 Search Functionality
**FR-5A-012: Search Implementation**
- Full-text search on `title` and `description` fields
- PostgreSQL: Use `ILIKE` or `tsvector` for performance
- Search query sanitized (prevent SQL injection)
- Results ranked by relevance (optional)

**FR-5A-013: Search API**
- New query parameter: `?search=keyword`
- Works with existing filters: `?search=meeting&status=pending`
- Returns matching tasks with search term highlighted (optional)

---

### 3.6 Filter and Sort
**FR-5A-014: Filter Combinations**
- Filters are additive (AND logic) - Filter by: status, priority, tags, due_date_range
- API supports multiple filter params
- Frontend filter UI with dropdowns/checkboxes

**FR-5A-015: Sort Implementation**
- API parameter: `?sort_by=due_date&sort_order=asc`
- Multiple sort: `?sort_by=priority,due_date`
- Default: `sort_by=due_date,priority&sort_order=asc,desc`
- Null values (no due date) sorted last

---

## 4. Technical Requirements

### 4.1 Database Schema Changes
**New Fields in `tasks` Table:**
```sql
ALTER TABLE tasks ADD COLUMN priority VARCHAR(10) NOT NULL DEFAULT 'medium' CHECK (priority IN ('high', 'medium', 'low'));
ALTER TABLE tasks ADD COLUMN due_date TIMESTAMP WITH TIME ZONE NULL;
ALTER TABLE tasks ADD COLUMN recurrence_rule VARCHAR(200) NULL;
ALTER TABLE tasks ADD COLUMN parent_task_id INTEGER NULL REFERENCES tasks(id);
CREATE INDEX idx_tasks_priority ON tasks(priority);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_parent_id ON tasks(parent_task_id);
```

**New `tags` Table:**
```sql
CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255) NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(50) NOT NULL,
    color VARCHAR(7) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, LOWER(name))
);
CREATE INDEX idx_tags_user_id ON tags(user_id);
```

**New `task_tags` Junction Table:**
```sql
CREATE TABLE task_tags (
    id SERIAL PRIMARY KEY,
    task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(task_id, tag_id)
);
CREATE INDEX idx_task_tags_task_id ON task_tags(task_id);
CREATE INDEX idx_task_tags_tag_id ON task_tags(tag_id);
```

**New `task_reminders` Table:**
```sql
CREATE TABLE task_reminders (
    id SERIAL PRIMARY KEY,
    task_id INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    remind_at TIMESTAMP WITH TIME ZONE NOT NULL,
    sent BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_task_reminders_task_id ON task_reminders(task_id);
CREATE INDEX idx_task_reminders_remind_at ON task_reminders(remind_at) WHERE sent = FALSE;
```

### 4.2 API Endpoints (Extensions)
**GET /api/{user_id}/tasks**
```
New Query Parameters:
- priority: 'high' | 'medium' | 'low' (multiple allowed)
- tags: comma-separated tag IDs or names
- due_before: ISO datetime (tasks due before this time)
- due_after: ISO datetime (tasks due after this time)
- overdue: boolean (show only overdue tasks)
- search: string (search term)
- sort_by: field name(s)
- sort_order: 'asc' | 'desc'
Response: Same task array with new fields included
```

**POST /api/{user_id}/tasks**
```
Extended Request Body:
{
  "title": "string (required)",
  "description": "string (optional)",
  "priority": "high|medium|low (optional, default: medium)",
  "due_date": "ISO datetime (optional)",
  "recurrence_rule": "string (optional)",
  "tags": ["tag1", "tag2"] (optional, max 10),
  "reminders": [
    {"offset_minutes": 60},
    {"offset_minutes": 1440}
  ] (optional)
}
Response: Created task with all fields
```

**PATCH /api/{user_id}/tasks/{task_id}**
```
Extended Request Body:
{
  "priority": "high|medium|low (optional)",
  "due_date": "ISO datetime (optional)",
  "recurrence_rule": "string (optional)",
  "tags": ["tag1", "tag2"] (optional)
}
Response: Updated task
```

**New Tag Endpoints:**
```
GET /api/{user_id}/tags - Returns all user tags with task counts
POST /api/{user_id}/tags - Create new tag - Body: {"name": "tag-name", "color": "#FF0000"}
PUT /api/{user_id}/tags/{tag_id} - Update tag (rename/recolor) - Body: {"name": "new-name", "color": "#00FF00"}
DELETE /api/{user_id}/tags/{tag_id} - Delete tag (removes from all tasks)
```

### 4.3 MCP Tools Updates
**Update Existing Tools:**
All existing MCP tools (add_task, list_tasks, update_task) must support new parameters:
- priority
- due_date
- tags
- recurrence_rule
- reminders

**New MCP Tools:**
```python
# Tool: manage_tags
{
  "name": "manage_tags",
  "description": "Create, list, update, or delete user tags",
  "parameters": {
    "user_id": "string (required)",
    "action": "list|create|update|delete",
    "tag_name": "string (required for create/update/delete)",
    "new_tag_name": "string (required for update)",
    "color": "string (optional for create/update)"
  }
}

# Tool: search_tasks
{
  "name": "search_tasks",
  "description": "Search tasks by keyword with optional filters",
  "parameters": {
    "user_id": "string (required)",
    "search_term": "string (required)",
    "filters": {
      "status": "pending|completed|all",
      "priority": "high|medium|low",
      "tags": ["tag1", "tag2"],
      "overdue": true
    }
  }
}
```

### 4.4 Background Jobs
**Job 1: Reminder Checker**
- Runs every 1 minute
- Query: `SELECT * FROM task_reminders WHERE remind_at <= NOW() AND sent = FALSE`
- For each reminder:
  - Trigger notification (browser push or in-app)
  - Mark as sent: `UPDATE task_reminders SET sent = TRUE WHERE id = ?`
  - Log failures for retry

**Job 2: Recurring Task Generator**
- Triggered when task marked complete (not background)
- Check if task has recurrence_rule
- Calculate next due date
- Create new task with same properties
- Link via parent_task_id

**Job 3: Unused Tag Cleanup (Optional)**
- Runs daily
- Delete tags with 0 associated tasks
- Query: `DELETE FROM tags WHERE id NOT IN (SELECT DISTINCT tag_id FROM task_tags)`

### 4.5 Frontend Changes
**New UI Components:**
- Priority selector (dropdown with color badges)
- Due date picker (datetime input)
- Tag input with autocomplete
- Recurrence pattern builder (simplified UI)
- Reminder offset selector
- Filter panel (collapsible sidebar)
- Sort dropdown (multi-select)
- Search bar (with debounce)
- Overdue badge/indicator

**UI Layout:**
- Filter panel on left (desktop) or collapsible (mobile)
- Search bar at top
- Sort dropdown next to search
- Task cards show: priority badge, due date, tags, overdue indicator

### 4.6 Chatbot Natural Language Processing
**Examples of Natural Language → Tool Calls:**
```
User: "Add high priority task to finish report by Friday 5 PM" → add_task(title="Finish report", priority="high", due_date="2026-02-07T17:00:00Z")
User: "Create weekly team meeting every Monday at 10 AM" → add_task(title="Team meeting", recurrence_rule="FREQ=WEEKLY;BYDAY=MO", due_date="next Monday 10:00")
User: "Tag this task with work and urgent" → update_task(task_id=X, tags=["work", "urgent"])
User: "Show me all high priority tasks due this week" → search_tasks(filters={priority="high", due_after="2026-02-03", due_before="2026-02-09"})
User: "What tasks are overdue?" → list_tasks(filters={overdue=true})
User: "Remind me 1 hour before the meeting" → update_task(task_id=X, reminders=[{offset_minutes=60}])
```

### 4.7 Data Migration Strategy
**Migration Scripts:**
1. `001_add_priority_column.sql` - Add priority field with default
2. `002_add_due_date_column.sql` - Add due_date field
3. `003_add_recurrence_columns.sql` - Add recurrence_rule and parent_task_id
4. `004_create_tags_table.sql` - Create tags table
5. `005_create_task_tags_table.sql` - Create junction table
6. `006_create_task_reminders_table.sql` - Create reminders table
7. `007_create_indexes.sql` - Add performance indexes

**Migration Execution:**
- Use Alembic or SQLModel migrations
- Test on staging database first
- Backup production database before migration
- Run migrations during low-traffic window
- Validate data integrity post-migration

### 4.8 Backward Compatibility
**Guarantees:**
- Existing tasks continue to work (new fields are optional/default)
- Existing API endpoints unchanged (new params are optional)
- Existing MCP tools work (new params optional)
- Phase III chatbot functionality preserved
- Phase IV Kubernetes deployment unaffected

**Deprecation Policy:**
- No features removed in Phase V Part A
- All Phase I-IV features remain functional
- Documentation updated to reflect new features

---

## 5. Non-Functional Requirements

### 5.1 Performance
**Response Times:**
- GET /tasks with filters: < 300ms (was 200ms, +filters overhead)
- GET /tasks with search: < 500ms (full-text search)
- POST /task with tags: < 250ms (was 200ms, +tag creation)
- Background reminder check: < 100ms per batch (100 reminders)
- Recurring task generation: < 150ms per task

**Database:**
- Indexes on all filter/sort fields
- Limit query results to 100 per page (pagination)
- Optimize tag queries (JOIN only when needed)
- Use prepared statements for repeated queries

### 5.2 Scalability
- Tag count per user: up to 100 unique tags
- Tags per task: max 10
- Reminders per task: max 5
- Recurring task chain: max 365 occurrences per year
- Search index: rebuild if performance degrades

### 5.3 Reliability
- Database constraints prevent invalid data
- Transactional integrity for multi-table operations
- Graceful degradation if background jobs fail
- Retry logic for failed reminders (up to 3 attempts)

### 5.4 Usability
- Filter/sort state preserved in URL query params (shareable)
- Tag autocomplete with max 10 suggestions
- Due date defaults to "end of today" if time not specified
- Overdue tasks shown prominently
- Clear visual hierarchy (priority colors)

### 5.5 Security
- All new endpoints require JWT authentication
- User isolation enforced (user_id filter on all queries)
- SQL injection prevention (parameterized queries)
- Input validation on all new fields
- Rate limiting on search endpoint (10 req/min per user)

---

## 6. Testing Requirements

### 6.1 Unit Tests
**Backend (FastAPI + SQLModel):**
- Test each new field validation
- Test recurrence pattern parsing
- Test next occurrence calculation
- Test tag creation and association
- Test search query building
- Test filter combinations
- Test sort logic

**Frontend (Next.js):**
- Test priority selector component
- Test due date picker
- Test tag input with autocomplete
- Test filter panel state management
- Test search debouncing
- Test sort dropdown

### 6.2 Integration Tests
- Test task creation with all new fields
- Test task update (partial updates)
- Test task deletion (cascade to tags/reminders)
- Test recurring task generation flow
- Test reminder triggering
- Test search with filters
- Test MCP tools with new parameters
- Test chatbot natural language parsing

### 6.3 End-to-End Tests
- User creates recurring task → completes → next occurrence generated
- User sets reminder → notification triggers at correct time
- User adds tags → filters by tag → sees correct tasks
- User searches keyword → sees highlighted results
- User sorts by priority → sees correct order
- User views overdue tasks → count is accurate

### 6.4 Performance Tests
- Load 1000 tasks → measure filter/search response time
- Simulate 100 users searching simultaneously
- Measure background job performance (1000 reminders)
- Test database query performance with indexes

### 6.5 Compatibility Tests
- Verify Phase III chatbot still works
- Verify Phase IV Kubernetes deployment works
- Verify existing REST API endpoints unchanged
- Test on multiple browsers (Chrome, Firefox, Safari)
- Test on mobile (responsive design)

---

## 7. Documentation Requirements

### 7.1 User Documentation
- Feature guide: How to use priorities, tags, due dates
- Recurring tasks tutorial with examples
- Search and filter guide
- Chatbot command reference (updated)

### 7.2 Developer Documentation
- API endpoint documentation (OpenAPI/Swagger)
- Database schema diagram (ERD)
- MCP tool specifications (updated)
- Migration guide
- Background job setup instructions

### 7.3 Architecture Documentation
- ADR (Architecture Decision Record) for recurrence pattern format
- ADR for tag system design
- ADR for reminder implementation
- Data flow diagram (task creation → reminder → notification)

---

## 8. Risks and Mitigations

### 8.1 Technical Risks
**Risk:** Recurrence pattern parsing complexity
- **Mitigation:** Use existing library (python-dateutil) or simplified subset of RFC 5545
- **Fallback:** Support only basic patterns (daily, weekly, monthly)

**Risk:** Background job reliability (reminders)
- **Mitigation:** Use proven job scheduler (Celery, APScheduler)
- **Fallback:** Cron job with error logging and retry

**Risk:** Search performance with large datasets
- **Mitigation:** Use PostgreSQL full-text search (tsvector)
- **Fallback:** Pagination and result limits

### 8.2 User Experience Risks
**Risk:** UI complexity with many new features
- **Mitigation:** Progressive disclosure (hide advanced features by default)
- **Fallback:** Guided tutorial for new users

**Risk:** Chatbot confusion with complex commands
- **Mitigation:** Robust NLP with fallback to clarification questions
- **Fallback:** Show example commands in UI

---

## 9. Success Metrics

### 9.1 Feature Adoption
- 80%+ of users set at least one priority
- 60%+ of users set at least one due date
- 50%+ of users create at least one tag
- 30%+ of users create recurring tasks
- 70%+ of users use search at least once

### 9.2 Performance Metrics
- All API endpoints meet response time targets
- Background jobs run without failures
- No database performance degradation
- Zero data loss during migration

### 9.3 Quality Metrics
- 90%+ test coverage for new code
- Zero critical bugs in production
- < 5 minor bugs reported in first week
- User satisfaction score > 4.0/5.0

---

## 10. Acceptance Criteria (Phase V Part A)

### 10.1 Feature Completeness
- [ ] All user stories implemented
- [ ] All functional requirements met
- [ ] All API endpoints functional
- [ ] All MCP tools updated
- [ ] Chatbot handles new commands

### 10.2 Quality Standards
- [ ] All tests passing (unit, integration, e2e)
- [ ] Code review completed
- [ ] Documentation finalized - [ ] Performance benchmarks met
- [ ] Security review passed

### 10.3 Deployment Readiness
- [ ] Database migrations tested
- [ ] Backward compatibility verified
- [ ] Phase IV deployment still works
- [ ] Background jobs configured
- [ ] Monitoring and logging enabled

### 10.4 User Acceptance
- [ ] Internal testing completed
- [ ] Beta user feedback collected
- [ ] Bug fixes applied
- [ ] User documentation reviewed
- [ ] Training materials prepared (if needed)

---

## 11. Timeline Estimate
**Assuming Spec-Driven Development with Gemini CLI:**

| Task | Estimated Time |
|------|----------------|
| Database schema design & migration | 2-3 hours |
| Backend API implementation (FastAPI) | 6-8 hours |
| MCP tools update | 3-4 hours |
| Frontend UI components | 8-10 hours |
| Chatbot NLP updates | 2-3 hours |
| Background jobs (reminders, recurring) | 4-5 hours |
| Testing (unit + integration) | 4-6 hours |
| Documentation | 2-3 hours |
| Bug fixes and polish | 2-4 hours |
| **Total** | **33-46 hours** |

**Calendar Time:** 5-7 days (assuming 6-8 hours/day)

---

## 12. Next Steps After Part A
Once Part A is complete and tested:
1. **Part B: Local Dapr Integration**
   - Install Dapr on Minikube
   - Convert to event-driven architecture
   - Add Kafka/Redpanda for events
   - Implement Pub/Sub, State, Bindings, Secrets
2. **Part C: Cloud Deployment**
   - Deploy to AKS/GKE/Oracle Cloud
   - Configure managed Kafka
   - Set up CI/CD pipeline
   - Enable monitoring and logging

---

## 13. Appendix

### 13.1 Recurrence Pattern Examples
```
Daily (every day): FREQ=DAILY;INTERVAL=1
Every 3 days: FREQ=DAILY;INTERVAL=3
Weekly (Monday and Wednesday): FREQ=WEEKLY;INTERVAL=1;BYDAY=MO,WE
Every 2 weeks (Friday): FREQ=WEEKLY;INTERVAL=2;BYDAY=FR
Monthly (15th of each month): FREQ=MONTHLY;INTERVAL=1;BYMONTHDAY=15
Yearly (birthday): FREQ=YEARLY;INTERVAL=1;BYMONTH=3;BYMONTHDAY=25
With end date: FREQ=DAILY;INTERVAL=1;UNTIL=20261231T235959Z
With occurrence count: FREQ=WEEKLY;INTERVAL=1;BYDAY=MO;COUNT=10
```

### 13.2 Priority Color Scheme
- High: #EF4444 (Red)
- Medium: #F59E0B (Amber/Orange)
- Low: #10B981 (Green)

### 13.3 Tag Naming Conventions
**Good Tag Names:**
- work
- personal
- urgent
- project-alpha
- meeting
- shopping
- health

**Bad Tag Names (Not Allowed):**
- tag with spaces
- tag/with/slashes
- tag"with"quotes
- TOOLONGNAMEEXCEEDSFIFTYCHARACTERSLIMITEXAMPLEHERE

---

## Document Status
**Status:** Ready for Constitution Update and Plan Generation
**Next Actions:**
1. Run `sp.constitution` → Updates constitution.md with Phase V principles
2. Run `sp.plan` → Generates technical architecture plan
3. Run `sp.tasks` → Breaks plan into atomic implementation tasks
4. Run `sp.implement` → Execute tasks with Gemini CLI

---
**End of Specification Document**
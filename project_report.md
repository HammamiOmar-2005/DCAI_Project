# Project Report: Intelligent University Timetabling System (MAS)

## 1. Executive Summary
The **Intelligent University Timetabling System** is a sophisticated Multi-Agent System (MAS) designed to automate the complex process of academic scheduling. It replaces traditional, error-prone manual entry with a deterministic, constraint-aware negotiation engine. The system prioritizes institutional efficiency, faculty work-life balance, and pedagogical requirements while delivering a premium, "Academic White" user experience.

---

## 2. Technical Stack
- **Backend Framework**: Flask (Python 3.13)
- **Database**: SQLite with SQLAlchemy ORM
- **Multi-Agent Framework**: Mesa (Agent-based modeling)
- **Frontend**: HTML5, Vanilla CSS3 (Custom Academic Theme), Font Awesome 6
- **Data Processing**: Pandas (for schedule export/analysis)

---

## 3. Core Architecture
### 3.1 Multi-Agent System (MAS)
The core scheduling logic is handled by a collection of specialized agents that negotiate to find conflict-free solutions:
- **TeacherAgent**: Protects faculty availability and course load limits.
- **GroupAgent**: Ensures student cohorts are not double-booked.
- **RoomAgent**: Manages facility occupancy and capacity constraints.
- **ConstraintAgent**: Verifies institutional rules (e.g., lunch breaks, gap times).
- **PreferenceAgent**: Optimizes schedules based on professor shift preferences.

### 3.2 Intelligent Negotiation Logic
- **Best-Fit Room Allocation**: The system automatically selects the smallest available room that fits a student group, preserving large lecture halls for bigger classes.
- **Deterministic Availability**: Faculty members select specific 90-minute blocks on a visual grid, eliminating "Day-only" ambiguity.
- **Load Balancing**: Strict enforcement of `max_load` prevents professor burnout.

---

## 4. Database Schema
The relational database is structured into five primary tables:
1. **Teachers**: Stores names, detailed availability strings (Day|Slot), and weekly load limits.
2. **Student Groups**: Tracks programs, academic years, and cohort sizes.
3. **Classrooms**: Logs facility capacity and specific equipment (Projectors/Labs).
4. **Courses**: Links curriculum modules to specific teachers and student cohorts.
5. **Schedule**: The output of the MAS negotiation, storing validated (Day, Slot, Room) triplets.

---

## 5. User Interface & Experience
### 5.1 Design Philosophy
- **"Academic White" Theme**: A clean, institutional-grade design using high-contrast typography (*Inter* and *Roboto Slab*) and professional blue/gray accents.
- **Micro-Animations**: Uses CSS transitions and `@keyframes` for smooth page loads and interactive feedback.
- **Mobile First**: All pages, including complex tables and the availability grid, are fully responsive and convert to card-views on small screens.

### 5.2 Key UI Features
- **In-Page Notifications**: Uses Flask Flashing for real-time success/error feedback without page redirection.
- **Interactive Timetable**: Supports list view, 2D grid view, and a dedicated "Print/PDF" mode for institutional distribution.
- **Constraint Visualization**: "Load Status" progress bars provide immediate visual feedback on faculty capacity.

---

## 6. How to Run & Use
1. **Environment**: Install dependencies via `pip install flask flask-sqlalchemy mesa pandas`.
2. **Initialization**: Running `app.py` automatically initializes the database schema.
3. **Workflow**:
   - Register Faculty with their specific availability grid.
   - Define student groups and facilities.
   - Create courses and assign them to teachers.
   - Click **"Generate Schedule"** to trigger the MAS negotiation.
   - Visualize and filter results in the **Weekly Schedule** grid.

---

## 7. Future Enhancements
- **Agent Learning**: Implementing reinforcement learning for the Preference Agent to improve scheduling satisfaction over time.
- **API Integration**: Syncing with Google Calendar or Microsoft Outlook for faculty schedules.
- **Room Equipment Logic**: Automated matching of courses needing specific labs to facilities with matching equipment tags.

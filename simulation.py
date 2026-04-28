from mesa import Model
from agents import TeacherAgent, GroupAgent, RoomAgent, SchedulerAgent, ConstraintAgent, PreferenceAgent

class TimetableModel(Model):
    """A model for university timetabling using MAS."""
    def __init__(self, teachers_data, groups_data, rooms_data, courses_data):
        super().__init__()
        
        # Days and Slots (Institutional Requirement: 08:30 - 16:15)
        self.days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        self.slots = ["08:30-10:00", "10:15-11:45", "13:00-14:30", "14:45-16:15"]
        
        # Create Agents
        self.teacher_agents = {}
        for t in teachers_data:
            agent = TeacherAgent(self, t.name, t.available_days, t.preferred_time)
            agent.db_id = t.teacher_id
            self.teacher_agents[t.teacher_id] = agent
            
        self.group_agents = {}
        for g in groups_data:
            agent = GroupAgent(self, g.program, g.year, g.group_size)
            agent.db_id = g.group_id
            self.group_agents[g.group_id] = agent
            
        self.room_agents = {}
        for r in rooms_data:
            agent = RoomAgent(self, r.name, r.capacity, r.equipment)
            agent.db_id = r.room_id
            self.room_agents[r.room_id] = agent
            
        # Helper Agents
        self.constraint_agent = ConstraintAgent(self)
        self.preference_agent = PreferenceAgent(self)
        
        self.courses_to_schedule = courses_data
        self.final_schedule = []

    def run_simulation(self):
        """Main scheduling logic using multi-agent negotiation."""
        # Sort courses to handle larger groups or specific constraints first (Simple Priority)
        sorted_courses = sorted(self.courses_to_schedule, key=lambda x: self.group_agents[x.group_id].group_size, reverse=True)

        for course in sorted_courses:
            best_slot = None
            max_score = -1
            
            teacher_agent = self.teacher_agents[course.teacher_id]
            group_agent = self.group_agents[course.group_id]
            
            # Iterate through possible days and slots
            for day in self.days:
                for slot in self.slots:
                    # Check basic availability
                    if teacher_agent.can_teach(day, slot) and group_agent.is_free(day, slot):
                        
                        # Find the most efficient available room (Best-Fit)
                        sorted_rooms = sorted(self.room_agents.values(), key=lambda r: r.capacity)
                        for room_agent in sorted_rooms:
                            if room_agent.is_available(day, slot, group_agent.group_size):
                                
                                # Validate with Constraint Agent
                                is_valid, msg = self.constraint_agent.validate(teacher_agent, group_agent, room_agent, day, slot)
                                
                                if is_valid:
                                    # Calculate score with Preference Agent
                                    score = self.preference_agent.get_score(teacher_agent, slot)
                                    
                                    if score > max_score:
                                        max_score = score
                                        best_slot = (day, slot, room_agent)

            # If a valid slot was found, assign it
            if best_slot:
                day, slot, room_agent = best_slot
                teacher_agent.assigned_slots.append((day, slot))
                group_agent.assigned_slots.append((day, slot))
                room_agent.assigned_slots.append((day, slot))
                
                self.final_schedule.append({
                    'course_id': course.course_id,
                    'room_id': room_agent.db_id,
                    'day': day,
                    'time_slot': slot
                })
                
        return self.final_schedule

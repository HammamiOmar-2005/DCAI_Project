from mesa import Agent

class TeacherAgent(Agent):
    """Represent a teacher with availability and preferences."""
    def __init__(self, model, name, available_days, preferred_time):
        super().__init__(model)
        self.name = name
        self.available_days = available_days.split(",")
        self.preferred_time = preferred_time
        self.assigned_slots = []

    def can_teach(self, day, time_slot):
        # The availability is now stored as "Day|Slot" (e.g., "Monday|08:30-10:00")
        slot_key = f"{day}|{time_slot}"
        
        if slot_key in self.available_days and (day, time_slot) not in self.assigned_slots:
            return True
        return False

class GroupAgent(Agent):
    """Represent a student group."""
    def __init__(self, model, program, year, group_size):
        super().__init__(model)
        self.program = program
        self.year = year
        self.group_size = group_size
        self.assigned_slots = []

    def is_free(self, day, time_slot):
        return (day, time_slot) not in self.assigned_slots

class RoomAgent(Agent):
    """Represent a classroom."""
    def __init__(self, model, name, capacity, equipment):
        super().__init__(model)
        self.name = name
        self.capacity = capacity
        self.equipment = equipment
        self.assigned_slots = []

    def is_available(self, day, time_slot, required_capacity):
        if self.capacity >= required_capacity and (day, time_slot) not in self.assigned_slots:
            return True
        return False

class ConstraintAgent(Agent):
    """Verifies whether scheduling proposals satisfy institutional constraints."""
    def __init__(self, model):
        super().__init__(model)

    def validate(self, teacher, group, room, day, slot):
        # Basic constraints: capacity and availability
        if room.capacity < group.group_size:
            return False, "Room capacity too small"
        if (day, slot) in teacher.assigned_slots:
            return False, "Teacher already busy"
        if (day, slot) in group.assigned_slots:
            return False, "Group already busy"
        return True, "Valid"

class PreferenceAgent(Agent):
    """Predicts preferred teaching time slots."""
    def __init__(self, model):
        super().__init__(model)

    def get_score(self, teacher, slot):
        # Higher score if the slot matches teacher preference
        if teacher.preferred_time in slot:
            return 10
        return 5

class SchedulerAgent(Agent):
    """Coordinates the scheduling process."""
    def __init__(self, model):
        super().__init__(model)

    def step(self):
        # Logic to match courses to slots will be here
        pass

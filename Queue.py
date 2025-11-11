from collections import deque

class EventQueue:
    def __init__(self):
        self.queue = deque()

    def add_event(self, event):
        self.queue.append(event)
        print(f"Event '{event}' added to queue.")

    def process_event(self):
        if not self.queue:
            print("No events to process.")
        else:
            event = self.queue.popleft()
            print(f"Processing event: {event}")

    def display_events(self):
        if not self.queue:
            print("No pending events.")
        else:
            print("Pending events:")
            for e in self.queue:
                print(" -", e)

    def cancel_event(self, event):
        if event in self.queue:
            self.queue.remove(event)
            print(f"Event '{event}' canceled.")
        else:
            print(f"Event '{event}' not found or already processed.")

# --- Example Usage ---
system = EventQueue()

system.add_event("User Login")
system.add_event("File Upload")
system.add_event("Email Notification")

system.display_events()
system.cancel_event("File Upload")
system.display_events()

system.process_event()
system.display_events()

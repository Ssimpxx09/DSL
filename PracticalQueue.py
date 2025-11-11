from collections import deque
import time

class EventProcessor:
    """
    A real-time event processing system using a Queue (collections.deque).
    Events are processed in First-In, First-Out (FIFO) order.
    """
    def __init__(self):
        # Use deque for O(1) time complexity for adding and removing from both ends.
        self.event_queue = deque()
        self.event_id_counter = 1

    def _create_event(self, description):
        """Helper to create a structured event with a unique ID and timestamp."""
        event = {
            "id": self.event_id_counter,
            "description": description,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        self.event_id_counter += 1
        return event

    def add_event(self, description):
        """
        Feature: Add an Event. Adds a new event to the end of the queue.
        """
        new_event = self._create_event(description)
        self.event_queue.append(new_event)
        print(f"Event Added: ID {new_event['id']} - '{description}'")

    def process_next_event(self):
        """
        Feature: Process the Next Event. Processes and removes the oldest event 
        (the one that has been in the queue the longest).
        """
        if not self.event_queue:
            print("No pending events to process. The queue is empty.")
            return None

        # Pop the oldest event (FIFO - from the left end of the deque)
        event_to_process = self.event_queue.popleft()
        
        print(f"\nProcessing Event:")
        print(f"   ID: {event_to_process['id']}")
        print(f"   Time: {event_to_process['timestamp']}")
        print(f"   Action: {event_to_process['description']}")
        print("   Status: Processed Successfully.")
        return event_to_process

    def display_pending_events(self):
        """
        Feature: Display Pending Events. Shows all events currently waiting to be processed.
        """
        if not self.event_queue:
            print("\nPending Events: None. The queue is empty.")
            return

        print(f"\nPending Events ({len(self.event_queue)} Total):")
        for i, event in enumerate(self.event_queue):
            print(f"   {i+1}. [ID {event['id']}] | Time: {event['timestamp']} | Task: '{event['description']}'")

    def cancel_event(self, event_id):
        """
        Feature: Cancel an Event. An event can be canceled if it has not been processed.
        This is done by removing the event from the internal queue.
        """
        if not self.event_queue:
            print(f"\nCancellation Failed: Event ID {event_id} not found (Queue is empty).")
            return

        # Create a new deque for events that are NOT the one being canceled
        new_queue = deque()
        found = False
        canceled_description = ""
        
        # Iterate over the existing queue
        while self.event_queue:
            event = self.event_queue.popleft()
            if event['id'] == event_id:
                # Event found and is skipped (i.e., cancelled)
                found = True
                canceled_description = event['description']
            else:
                # Event is kept and added to the new queue
                new_queue.append(event)
        
        # Replace the old queue with the new one
        self.event_queue = new_queue

        if found:
            print(f"\nEvent ID {event_id} successfully CANCELLED ('{canceled_description}').")
        else:
            print(f"\nCancellation Failed: Event ID {event_id} not found in pending events.")


# --- Demonstration ---
if __name__ == "__main__":
    processor = EventProcessor()
    
    # 1. Add Events
    print("--- Adding Events ---")
    processor.add_event("Send confirmation email to user.")  # ID 1
    processor.add_event("Update inventory level in database.") # ID 2
    processor.add_event("Generate daily sales report.")      # ID 3
    processor.add_event("Backup system logs.")               # ID 4
    
    # 2. Display Pending Events
    processor.display_pending_events()

    # 3. Process the Next Event (Oldest one - ID 1)
    processor.process_next_event()

    # 4. Cancel an Event (Cancel ID 3)
    processor.cancel_event(3)
    
    # 5. Display Remaining Pending Events
    processor.display_pending_events()
    
    # 6. Process the Next Event (ID 2, since ID 1 was processed and ID 3 was cancelled)
    processor.process_next_event()
    
    # 7. Attempt to cancel an event that no longer exists
    processor.cancel_event(1)
from dataclasses import dataclass


@dataclass
class Todo:
    """Represents a single task in the todo application.

    Attributes:
        id: Unique sequential identifier (starting from 1)
        title: Task description (1-1000 characters, non-empty)
        completed: Completion status (False by default, can be toggled)
    """

    id: int
    title: str
    completed: bool

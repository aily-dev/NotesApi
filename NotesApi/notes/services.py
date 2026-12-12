from .models import Note

def get_user_notes(user):
    return Note.objects.filter(
        user=user).order_by("created_at")

def create_note(user, validation_data):
    return Note.objects.create(user=user, **validation_data)

def get_note(note_id, user):
    return Note.objects.get(
        id=note_id,
        user=user
    )

def delete_note(note):
    note.delete()
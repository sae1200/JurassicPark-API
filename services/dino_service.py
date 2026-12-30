from dino_app.models.dinos import NewDino, PatchDino
from dino_app import dino_database as ddb


def get_all_dinos():
    return ddb.get_all_dinos()


def get_dino(dId: int):
    return ddb.get_dino(dId)


def add_dino(dino: NewDino):
    new_id = ddb.add_dino(dino)
    if not new_id:
        return None
    return ddb.get_dino(new_id)


def update_dino(dId: int, new_dino: NewDino):
    changes = new_dino.model_dump()
    if not ddb.update_dino(dId, changes):
        return None
    return ddb.get_dino(dId)


def patch_dino(dId: int, dino_changes: PatchDino):
    changes = dino_changes.model_dump(exclude_unset=True)
    if not changes:
        return False
    if not ddb.update_dino(dId, changes):
        return None
    return ddb.get_dino(dId)


def delete_dino(dId: int):
    return ddb.delete_dino(dId)

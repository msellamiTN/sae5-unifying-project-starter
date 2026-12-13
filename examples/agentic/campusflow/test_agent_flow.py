import unittest
from agent_flow import Room, Reservation, search_available, prepare_booking, confirm_booking


class CampusFlowTests(unittest.TestCase):
    def setUp(self):
        self.room = Room("R-204", "campus-a", 30, frozenset({"projector", "wifi"}))
        self.reservations = []

    def test_search_filters_capacity_equipment_and_tenant(self):
        result = search_available(
            [self.room], [], "campus-a", 25, ["projector"],
            "2026-12-15T13:00:00Z", "2026-12-15T15:00:00Z"
        )
        self.assertEqual([r.room_id for r in result], ["R-204"])
        self.assertEqual(search_available(
            [self.room], [], "campus-b", 25, [], 
            "2026-12-15T13:00:00Z", "2026-12-15T15:00:00Z"
        ), [])

    def test_confirmation_requires_user_approval(self):
        prepared = prepare_booking(self.room, "2026-12-15T13:00:00Z",
                                   "2026-12-15T15:00:00Z", "teacher-1")
        with self.assertRaises(PermissionError):
            confirm_booking(prepared, prepared["proposal_hash"], False,
                            "campus-a", self.reservations)

    def test_approved_confirmation_creates_booking(self):
        prepared = prepare_booking(self.room, "2026-12-15T13:00:00Z",
                                   "2026-12-15T15:00:00Z", "teacher-1")
        result = confirm_booking(prepared, prepared["proposal_hash"], True,
                                 "campus-a", self.reservations)
        self.assertEqual(result["status"], "CONFIRMED")
        self.assertEqual(len(self.reservations), 1)

    def test_conflicting_reservation_is_rejected(self):
        prepared = prepare_booking(self.room, "2026-12-15T13:00:00Z",
                                   "2026-12-15T15:00:00Z", "teacher-1")
        self.reservations.append(Reservation(
            "R-204", "campus-a", "2026-12-15T14:00:00Z", "2026-12-15T16:00:00Z"
        ))
        with self.assertRaises(ValueError):
            confirm_booking(prepared, prepared["proposal_hash"], True,
                            "campus-a", self.reservations)


if __name__ == "__main__":
    unittest.main()

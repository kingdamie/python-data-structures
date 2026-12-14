from django.test import TestCase
from django.urls import reverse


class EndpointTests(TestCase):
    def test_index_lists_every_endpoint(self):
        response = self.client.get(reverse("api:index"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("big-o", response.json())

    def test_array_binary_search_takes_fewer_steps(self):
        data = self.client.get(reverse("api:array"), {"find": 6000}).json()
        self.assertEqual(data["binary_search"]["index"], 6)
        self.assertLess(data["binary_search"]["steps"], data["linear_search"]["steps"])

    def test_array_bad_number_uses_default(self):
        response = self.client.get(reverse("api:array"), {"find": "abc"})
        self.assertEqual(response.status_code, 200)

    def test_linked_list_add(self):
        data = self.client.get(reverse("api:linked-list"), {"add": "Song Z"}).json()
        self.assertEqual(data["playlist"][0], "Song Z")

    def test_stack_undo(self):
        data = self.client.get(reverse("api:stack"), {"undo": 2}).json()
        self.assertEqual(data["undone"], ["removed rice", "added beans"])
        self.assertEqual(data["actions_left"], ["added rice"])

    def test_queue_order(self):
        data = self.client.get(reverse("api:queue"), {"join": "Bola"}).json()
        self.assertEqual(data["served_in_order"], ["Tunde", "Amaka", "Musa", "Bola"])

    def test_heap_handles_urgent_first(self):
        data = self.client.get(reverse("api:heap")).json()
        priorities = [ticket["priority"] for ticket in data["handled_in_order"]]
        self.assertEqual(priorities, [1, 1, 2, 3])

    def test_hashmap_lookup(self):
        data = self.client.get(reverse("api:hashmap"), {"name": "Musa"}).json()
        self.assertEqual(data["phone"], "0803 000 0003")

    def test_binary_tree_sorted(self):
        data = self.client.get(reverse("api:binary-tree")).json()
        self.assertEqual(data["sorted"], sorted(data["scores"]))

    def test_big_o_limits_n(self):
        data = self.client.get(reverse("api:big-o"), {"n": 99_999_999}).json()
        self.assertEqual(data["n"], 1_000_000)

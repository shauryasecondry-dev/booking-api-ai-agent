from loaders.data_loader import DataLoader
from graph.tool_router_node import ToolRouter

loader = DataLoader()
loader.load_all_data()

router = ToolRouter(loader)

print(
    router.reminder.send_both_reminders("A001")
)
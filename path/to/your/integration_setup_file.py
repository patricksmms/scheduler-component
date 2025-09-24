# Updated integration setup

# This file was updated to use `async_forward_entry_setups` instead of `async_forward_entry_setup`
# Please make sure to review the changes and test accordingly.

# Example of usage
async def setup_entry(config):
    await config.async_forward_entry_setups()  # Updated method

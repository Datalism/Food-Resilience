# Demonstration scenarios

These scenario notes are intended for workshops and tests. v0.1 does not automatically execute all scenario steps.

## 1. Normal aggregation
Municipal kitchens need 20 tonnes of potatoes. The matcher aggregates several smaller producer offers. Verify that inventory is unchanged until a buyer explicitly accepts the proposal.

## 2. Drought signal
Create a severity-4 drought disruption for Östergötland, then regenerate the proposal. Verify that the matcher penalises affected supply and displays the reason rather than silently hiding the producer.

## 3. Fertilizer stress
Create a fertilizer disruption. In v0.1 this is a visible risk signal rather than a crop-yield model. Future versions can connect input shocks to expected production ranges.

## 4. Emergency mode
Attempt to activate emergency mode as a regional coordinator (must fail), then as an emergency authority without legal basis (must fail), then with a legal basis (may succeed). This demonstrates that the algorithm cannot confer public authority on itself.

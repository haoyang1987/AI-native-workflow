import snapshot from "../../inputs/CONFIG_APPROVED_SNAPSHOT.json" with { type: "json" };

const { limits, not_runtime_config, technical_values_to_determine_inside_approved_bounds,
  ...approved } = snapshot;

export const RUNTIME_CONFIG = approved;

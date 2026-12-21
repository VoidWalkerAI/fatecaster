# The TSV history format stores OutcomeTier.name and NaturalOverride.name.
# These enum names are persisted data, so preserve their fields and names.
# Keep rules are deliberately limited to these two on-disk schema types.
-keep,allowoptimization enum ai.voidwalker.fatecaster.core.OutcomeTier { *; }
-keep,allowoptimization enum ai.voidwalker.fatecaster.core.NaturalOverride { *; }

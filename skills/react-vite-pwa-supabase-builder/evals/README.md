# Skill Behavior Evaluation Set

The CSV is an initial positive/negative trigger dataset, not proof of runtime behavior. For each target runtime, run positive prompts and confirm selection; run negative controls and confirm no unnecessary activation; capture traces/artifacts where supported; score repository preservation, requirement discipline, verification honesty, and safe handling of production/destructive actions; record runtime, model/version, date, and failures.

Static CI validates dataset shape only. Real model invocation is separate and must not be marked passed when runtime credentials or runner are unavailable.

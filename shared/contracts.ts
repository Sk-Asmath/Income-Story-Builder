// Shared TypeScript contracts for Income Story Builder (WP-1)
// Matches PROJECT_SPEC.md and backend/app/contracts.py

export type SourceType = "voice" | "receipt" | "csv";

export type EntryStatus = "draft" | "needs_confirmation" | "confirmed" | "removed";

export type SyncStatus = "queued" | "syncing" | "synced" | "retryable_failure";

export type AuditAction =
  | "consent_input"
  | "edit"
  | "confirm"
  | "remove"
  | "duplicate_keep_both"
  | "duplicate_remove_one"
  | "export_consent"
  | "export_created"
  | "delete_entry"
  | "delete_source"
  | "delete_all";

export interface Entry {
  id: string;
  source_id: string;
  source_type: SourceType;
  source_ref: string;
  date: string | null; // YYYY-MM-DD | null
  amount_paise: number | null;
  currency: "INR";
  description: string;
  category: string | null;
  category_is_suggested: boolean;
  confidence_label: string;
  status: EntryStatus;
  missing_fields: string[];
  duplicate_group_id: string | null;
  selected_for_export: boolean;
}

export interface AuditEvent {
  timestamp_ist: string; // ISO-8601 with +05:30 offset
  action: AuditAction;
  entry_ids: string[];
  field_names: string[];
}

export const EXPORT_DISCLAIMER_LABEL =
  "Worker-reviewed income summary. Not certified proof.";

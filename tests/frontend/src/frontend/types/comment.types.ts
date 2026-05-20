/**
 * Comment Types
 *
 * Trace ID: CODE-FE-TYPES-COMMENT-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-003
 */

/**
 * Comment entity type
 * Trace: DATA-COMMENT-001
 */
export interface Comment {
  id: number;
  issue_id: number;
  user_id: number;
  content: string;
  created_at: string;
}

/**
 * Comment creation payload
 */
export interface CommentCreate {
  content: string;
}

/**
 * Comment state
 */
export interface CommentState {
  comments: Comment[];
  loading: boolean;
  error: string | null;
}

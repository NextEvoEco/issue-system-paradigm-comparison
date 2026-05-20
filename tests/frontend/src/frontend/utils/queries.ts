/**
 * Query Builder Utilities
 *
 * Trace ID: CODE-FE-UTILS-QUERIES-001
 * SDS Trace: SDS-INT-FE-001
 * CIS Trace: DC-ISSUE-004
 */

import type { IssueFilters } from '../types/issue.types';

/**
 * Build query string for issue list API
 * Trace: STS-TC-UNIT-008, STS-TC-UNIT-009, DC-ISSUE-004
 */
export function build_issue_query(filters: IssueFilters): string {
  const params: string[] = [];

  if (filters.status && filters.status !== '') {
    params.push(`status=${filters.status}`);
  }

  if (filters.search && filters.search !== '') {
    params.push(`search=${filters.search}`);
  }

  return params.length > 0 ? `?${params.join('&')}` : '';
}

/**
 * Parse query string from URL into filters
 */
export function parse_issue_query(queryString: string): IssueFilters {
  const params = new URLSearchParams(queryString);
  const filters: IssueFilters = {};

  const status = params.get('status');
  if (status && status !== '') {
    filters.status = status as any;
  }

  const search = params.get('search');
  if (search) {
    filters.search = search;
  }

  return filters;
}

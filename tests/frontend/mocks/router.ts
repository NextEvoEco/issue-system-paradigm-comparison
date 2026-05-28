/**
 * Mock Router Implementation for Frontend Testing
 * Simulates React Router behavior for frontend tests
 */

export interface MockLocation {
  pathname: string;
  search: string;
  hash: string;
  state: any;
}

export interface MockHistory {
  length: number;
  location: MockLocation;
  action: string;
  push: (path: string, state?: any) => void;
  replace: (path: string, state?: any) => void;
  go: (delta: number) => void;
  goBack: () => void;
  goForward: () => void;
  block: (prompt: boolean | string) => () => void;
}

export interface MockRouter {
  location: MockLocation;
  history: MockHistory;
  navigate: (path: string, options?: any) => void;
  params: Record<string, string>;
}

class MockRouterImpl {
  private currentPath: string = '/';
  private currentSearch: string = '';
  private currentHash: string = '';
  private currentState: any = null;
  private historyStack: string[] = ['/'];
  private historyIndex: number = 0;
  private routeParams: Record<string, string> = {};

  getLocation(): MockLocation {
    return {
      pathname: this.currentPath,
      search: this.currentSearch,
      hash: this.currentHash,
      state: this.currentState
    };
  }

  getHistory(): MockHistory {
    return {
      length: this.historyStack.length,
      location: this.getLocation(),
      action: 'POP',
      push: (path: string, state?: any) => {
        this.push(path, state);
      },
      replace: (path: string, state?: any) => {
        this.replace(path, state);
      },
      go: (delta: number) => {
        this.go(delta);
      },
      goBack: () => {
        this.go(-1);
      },
      goForward: () => {
        this.go(1);
      },
      block: (prompt: boolean | string) => {
        // Return unblock function
        return () => {};
      }
    };
  }

  navigate(path: string, options: any = {}): void {
    if (options.replace) {
      this.replace(path, options.state);
    } else {
      this.push(path, options.state);
    }
  }

  push(path: string, state?: any): void {
    // Update history stack
    this.historyStack = this.historyStack.slice(0, this.historyIndex + 1);
    this.historyStack.push(path);
    this.historyIndex = this.historyStack.length - 1;

    // Update current location
    this.currentPath = path;
    this.currentState = state;

    // Parse params from path
    this.parseParams(path);
  }

  replace(path: string, state?: any): void {
    // Replace current location in history
    this.historyStack[this.historyIndex] = path;

    // Update current location
    this.currentPath = path;
    this.currentState = state;

    // Parse params from path
    this.parseParams(path);
  }

  go(delta: number): void {
    const newIndex = this.historyIndex + delta;

    if (newIndex >= 0 && newIndex < this.historyStack.length) {
      this.historyIndex = newIndex;
      this.currentPath = this.historyStack[newIndex];
      this.parseParams(this.currentPath);
    }
  }

  getParams(): Record<string, string> {
    return { ...this.routeParams };
  }

  private parseParams(path: string): void {
    this.routeParams = {};

    // Parse URL params like /issues/:issueId
    const pathParts = path.split('/');

    // Common route patterns
    if (pathParts[1] === 'issues' && pathParts[2] && pathParts[2] !== '' && !path.includes('/create')) {
      this.routeParams.issueId = pathParts[2];
    }

    if (pathParts[1] === 'comments' && pathParts[2]) {
      this.routeParams.commentId = pathParts[2];
    }
  }

  reset(): void {
    this.currentPath = '/';
    this.currentSearch = '';
    this.currentHash = '';
    this.currentState = null;
    this.historyStack = ['/'];
    this.historyIndex = 0;
    this.routeParams = {};
  }
}

// Global mock router instance
const mockRouterImpl = new MockRouterImpl();

// Export mock router interface
export const mockRouter: MockRouter = {
  get location(): MockLocation {
    return mockRouterImpl.getLocation();
  },

  get history(): MockHistory {
    return mockRouterImpl.getHistory();
  },

  navigate(path: string, options?: any): void {
    mockRouterImpl.navigate(path, options);
  },

  get params(): Record<string, string> {
    return mockRouterImpl.getParams();
  }
};

// Helper function to reset mock router
export function resetMockRouter(): void {
  mockRouterImpl.reset();
}

// Helper function to get current path
export function getCurrentPath(): string {
  return mockRouterImpl.getLocation().pathname;
}

// Helper function to navigate programmatically
export function navigateTo(path: string, state?: any): void {
  mockRouterImpl.push(path, state);
}

// Helper function to check current location
export function isAtPath(path: string): boolean {
  return mockRouterImpl.getLocation().pathname === path;
}
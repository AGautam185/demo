export const environment = {
  production: false,
  apiUrl: (globalThis as any).BACKEND_URL ?? 'http://localhost:8000',
};


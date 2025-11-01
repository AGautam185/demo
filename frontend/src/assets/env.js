(function setRuntimeConfig() {
  const defaultUrl = 'http://localhost:8000';
  if (typeof window !== 'undefined') {
    window.BACKEND_URL = window.BACKEND_URL || defaultUrl;
  }
})();


interface TelegramWebApp {
  expand: () => void;
  themeParams?: {
    bg_color?: string;
    text_color?: string;
  };
  backgroundColor?: string;
}

declare global {
  interface Window {
    Telegram?: {
      WebApp?: TelegramWebApp;
    };
  }
}

export function initTelegramIntegration(): void {
  const tg = window.Telegram?.WebApp;
  if (!tg) return;
  
  try {
    tg.expand();
    const bg = tg.themeParams?.bg_color || tg.backgroundColor;
    const text = tg.themeParams?.text_color;
    if (bg) {
      document.documentElement.style.setProperty('--tg-bg', bg);
    }
    if (text) {
      document.documentElement.style.setProperty('--tg-text', text);
    }
  } catch (error) {
    console.warn('Failed to initialize Telegram integration:', error);
  }
}

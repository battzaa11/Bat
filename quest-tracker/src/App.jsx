import { useState } from 'react';
import { GameProvider } from './context/GameContext';
import TopHUD from './components/layout/TopHUD';
import NavBar from './components/layout/NavBar';
import EventWatcher from './components/common/EventWatcher';
import DashboardPage from './components/dashboard/DashboardPage';
import ActivitiesPage from './components/activities/ActivitiesPage';
import ShopPage from './components/shop/ShopPage';
import HistoryPage from './components/history/HistoryPage';

const PAGES = {
  dashboard: DashboardPage,
  activities: ActivitiesPage,
  shop: ShopPage,
  history: HistoryPage,
};

export default function App() {
  const [tab, setTab] = useState('dashboard');
  const Page = PAGES[tab];

  return (
    <GameProvider>
      <div className="min-h-screen pb-24">
        <TopHUD />
        <main className="mx-auto max-w-3xl px-4 py-4">
          <Page />
        </main>
        <NavBar tab={tab} setTab={setTab} />
        <EventWatcher />
      </div>
    </GameProvider>
  );
}

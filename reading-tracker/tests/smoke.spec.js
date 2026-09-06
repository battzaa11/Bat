import { test, expect } from '@playwright/test';

// End-to-end smoke test covering the app's three tabs and the full
// want-to-read -> reading -> finished lifecycle, including the commonplace
// card system and reread-due surfacing. One long test rather than several
// small ones because each step depends on state built up by the previous
// one (the same book, moving through the app, in the same browser storage).
test('add a book, capture a card, finish it, and see it in the catalog and log', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByText('Commonplace')).toBeVisible();

  await test.step('add a book as currently reading', async () => {
    await page.getByText('+ Add a Book').click();
    const form = page.locator('form');
    await form.locator('input').nth(0).fill('The Obstacle Is the Way');
    await form.locator('input').nth(1).fill('Ryan Holiday');
    await form.locator('input[type="number"]').fill('224');
    await form.locator('select').selectOption('reading');
    await form.getByRole('button', { name: 'Add', exact: true }).click();

    await expect(page.getByText('The Obstacle Is the Way')).toBeVisible();
  });

  await test.step('capture a commonplace card from the book', async () => {
    await page.getByText('The Obstacle Is the Way').click();
    await page.getByRole('button', { name: '+ Card' }).click();

    await page.locator('textarea').fill('The obstacle in the path becomes the path.');
    await page.locator('input[type="number"]').fill('5');

    const themeInput = page.getByPlaceholder('Type a theme, press Enter');
    await themeInput.fill('Stoicism');
    await themeInput.press('Enter');
    await themeInput.fill('Discipline');
    await themeInput.press('Enter');

    await page.getByRole('button', { name: 'Save Card' }).click();
    await expect(page.getByText('The obstacle in the path becomes the path.')).toBeVisible();
  });

  await test.step('mark it finished with a rating, take, and favorite it', async () => {
    await page.getByRole('button', { name: 'Mark Finished' }).click();
    await page.locator('button[aria-label*="star"]').nth(3).click();
    await page.getByPlaceholder("What's the one thing worth remembering?").fill('Turn obstacles into fuel.');
    await page.getByRole('button', { name: 'Save', exact: true }).click();

    await page.getByTitle('Toggle favorite').click();
    await page.mouse.click(20, 20); // close the modal via the backdrop
  });

  await test.step('the card is browsable by theme and by book in the Card Catalog', async () => {
    await page.locator('nav button', { hasText: 'Cards' }).click();

    await expect(page.getByText('The obstacle in the path becomes the path.')).toBeVisible();
    await expect(page.getByText('Stoicism').first()).toBeVisible();
    await expect(page.getByText('Discipline').first()).toBeVisible();

    await page.locator('main select').selectOption({ label: 'The Obstacle Is the Way' });
    await expect(page.getByText('The obstacle in the path becomes the path.')).toBeVisible();
  });

  await test.step('the finished book shows up in the yearly Reading Log', async () => {
    await page.locator('nav button', { hasText: 'Log' }).click();

    const year = String(new Date().getFullYear());
    await expect(page.getByText(year, { exact: true })).toBeVisible();
    await expect(page.getByText('The Obstacle Is the Way')).toBeVisible();
    await expect(page.getByText('Turn obstacles into fuel.')).toBeVisible();
  });

  await test.step('a favorite finished long enough ago surfaces as due for a reread', async () => {
    await page.evaluate(() => {
      const raw = JSON.parse(localStorage.getItem('reading-tracker-state-v1'));
      raw.books[0].dateFinished = '2000-01-01';
      localStorage.setItem('reading-tracker-state-v1', JSON.stringify(raw));
    });
    await page.reload();
    await page.locator('nav button', { hasText: 'Log' }).click();

    await expect(page.getByText('Due for a Reread')).toBeVisible();
  });
});

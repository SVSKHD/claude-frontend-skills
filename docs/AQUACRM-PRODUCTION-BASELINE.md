# AquaCRM production baseline — feature-parity source of truth

Extracted from `SVSKHD/AQUACRM25DEV` at commit `92f7724d11f7c6b05615c4bcb48fa9650f5ef010` (package version 1.0.106).
Read-only clone; production was not modified.

## Stack

| | |
| --- | --- |
| Framework | React 19 + react-router-dom 7 |
| Build | Vite, TypeScript (3 tsconfig projects) |
| Styling | Tailwind CSS + PostCSS |
| Motion | framer-motion 12 |
| Icons | lucide-react |
| PDF | jspdf + jspdf-autotable + pdfjs-dist |
| Excel | write-excel-file |
| Audio | wavesurfer.js + @wavesurfer/react |
| HTTP | axios |

Source size: 301 files (146 tsx, 144 ts).

## Routes (17 Route elements)

```
*
/
/admin/invoice/:id
/dashboard
/invoice
/invoice/:id
/invoice/easy
/invoices/report/:month/:year?
/login
/needs-seo
/needs-seo/:pageKey
/register
/service
/service/invoice/:id
/ui
```

## Primary workspaces (23)

| # | id | Label |
| --- | --- | --- |
| 1 | `dashboard` | Dashboard |
| 2 | `analytics` | Live Analytics |
| 3 | `leads` | Leads |
| 4 | `customers` | Customers |
| 5 | `deals` | Deals |
| 6 | `activities` | Activities |
| 7 | `invoices` | Invoices |
| 8 | `quotations` | Quotations |
| 9 | `pre-invoices` | Pre-invoices
| 10 | `stocks` | Stocks |
| 11 | `products` | Products |
| 12 | `content-automation` | Blog Automation |
| 13 | `social-posts` | Social Posts |
| 14 | `orders` | Orders |
| 15 | `notifications` | Notifications |
| 16 | `whatsapp` | WhatsApp |
| 17 | `service-reminders` | Service Reminders |
| 18 | `reports` | Reports |
| 19 | `seo` | SEO |
| 20 | `ai` | AI Assistant |
| 21 | `jobs` | Scheduled Jobs |
| 22 | `commerce-admin` | Commerce Admin |
| 23 | `settings` | Settings |

## Sub-navigation groups (7)

| Parent workspace | Group label | Items |
| --- | --- | --- |
| `leads` | Lead views | pending, cod, paid, all |
| `customers` | Customer sources | online, offline |
| `products` | Product views | products, categories, subcategories, blogs |
| `commerce-admin` | Administration | roles, staff, coupons, referrals, payments, audit |
| `settings` | Settings | environment |
| `content-automation` | Blog automation | slots, studio, settings |
| `seo` / `ai` | SEO & Assistant views | seo, autopilot, links, data, chat |

## Workspace tab components (25)

```
AIAssistantTab.tsx
ActivitiesTab.tsx
AnalyticsTab.tsx
CommerceAdminTab.tsx
ContentAutomationTab.tsx
ContentSlotBoard.tsx
CustomersTab.tsx
DashboardOverview.tsx
DealsTab.tsx
ImageStudioTab.tsx
InvoicesTab.tsx
JobsTab.tsx
LeadsTab.tsx
NotificationsTab.tsx
OrdersTab.tsx
PreInvoicesTab.tsx
ProductsTab.tsx
QuotationsTab.tsx
ReportsTab.tsx
SeoTab.tsx
ServiceRemindersTab.tsx
SettingsTab.tsx
SocialPostsTab.tsx
StockTab.tsx
WhatsAppTab.tsx
```

## Modular feature areas (11)

```
ai
content
invoices
jobs
notifications
preinvoices
products
reports
settings
social
stock
```

## Service layer (25 services, 91 distinct endpoint paths)

```
aiService.ts
analyticsService.ts
api.ts
apiService.ts
aquaEnvService.ts
blogAI.ts
blogTypes.ts
categoryPhotos.ts
commerceAdminService.ts
contentAutomationService.ts
crmOrdersService.ts
customerProfilesService.ts
easyInvoiceDrafts.ts
gstinPortal.ts
invoiceAI.ts
jobsService.ts
metaConnectionService.ts
mockData.ts
notify.ts
paymentLinksService.ts
preInvoicesService.ts
quotationsService.ts
seoMappingService.ts
seoService.ts
socialPostsService.ts
```

## Financial / GST correctness surface

| File | Role |
| --- | --- |
| `src/utils/gstReport.ts` | GST report engine — must stay pure (enforced by the checker) |
| `src/utils/gstReportExport.ts` | GST export formatting |
| `src/utils/gstCertificateParser.ts` | GST certificate parsing |
| `src/utils/gstin.ts` | GSTIN validation |
| `src/utils/priceUtils.ts` | Price maths |
| `src/utils/invoicePdfPriceUtils.ts` | Invoice PDF price maths |
| `src/components/modular/reports/GSTFilingReport.tsx` | GST filing UI |

### Existing production guard scripts

| Script | Purpose |
| --- | --- |
| `scripts/check-gst-report.cjs` | Asserts GST maths: B2B/B2C sectioning, CGST/SGST vs IGST by place-of-supply, taxable/gross totals |
| `scripts/check-invoice-ai.cjs` | Invoice AI extraction guard |
| `scripts/check-ui-consistency.cjs` | UI consistency baseline (`ui:audit`, `ui:strict`) |
| `scripts/scan-components.cjs` | Component inventory (`docs:scan`) |

**These are the invariants any prototype must not regress.** The GST checker
pins concrete values: a Rs.11,800 line at 18% must yield taxable 10,000 /
CGST 900 / SGST 900 / IGST 0 / gross 11,800 intra-state, and flip to IGST 1,800
with CGST/SGST 0 when place-of-supply differs from the seller state.

## Permission model

Defined in `src/utils/permissions.ts`, mirroring the backend:

- Legacy numeric `role === 1` ⇒ admin.
- `roleRef.slug === "super-admin"` ⇒ admin.
- Otherwise: `directPermissions[]`, then `roleRef.permissions[]` gated on `roleRef.isActive`.
- `resolveStaffPermission` returns **null** when the login payload references a
  role only by id — callers must then ask the API. A prototype that treats null
  as false will silently hide permitted actions.

Access hooks: useJobsAccess.ts usePreInvoiceAccess.ts useSettingsAccess.ts 

## Keyboard / navigation affordances

- Cmd/Ctrl+L locks the screen (`LockScreen.tsx`).
- `QuickNav.tsx` with tests, plus `src/config/quickActions.ts`.
- `useKeyboardShortcut.ts` hook.
- Re-login flow: `reLoginScreen.tsx` + `reloginContext.tsx`.

## Draft-persistence affordances

`useFormDraftSession`, `usePersistentFormDraft`, `usePersistentNativeFormDraft`,
`useSharedEasyDraft` — the production CRM preserves in-progress form state.
Any prototype missing this loses work on navigation.

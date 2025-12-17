# Frontend Documentation

## Project Setup

### Tech Stack
- **React 18**: UI framework
- **TypeScript**: Type safety
- **Vite**: Build tool
- **Tailwind CSS**: Styling (with custom CSS)
- **Axios**: HTTP client
- **Lucide React**: Icons

### Installation

```bash
cd frontend
npm install
```

### Development

```bash
npm run dev
```

Server runs at `http://localhost:5173`

### Production Build

```bash
npm run build
npm run preview
```

---

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── QueryInput.tsx          # Search/query input
│   │   ├── SynthesisCard.tsx       # AI summary
│   │   ├── AgentOutputCard.tsx     # Individual agent results
│   │   ├── ReportPreview.tsx       # Full report preview
│   │   └── Sidebar.tsx              # Saved chats & wishlist
│   ├── services/
│   │   └── api.ts                   # Backend API client
│   ├── types/
│   │   └── index.ts                 # TypeScript interfaces
│   ├── App.tsx                      # Main app component
│   ├── App.css                      # App styles
│   ├── index.css                    # Component styles
│   └── main.tsx                     # Entry point
├── index.html                       # HTML template
├── vite.config.ts                   # Vite configuration
├── tsconfig.json                    # TypeScript config
├── package.json                     # Dependencies
└── README.md                        # This file
```

---

## Component Overview

### App.tsx (Main)
**Responsibilities:**
- Main orchestration and state management
- Query handling
- Chat history management
- Response rendering
- Loading state management

**Key States:**
- `loading`: Boolean for API call in progress
- `response`: QueryResponse from API
- `chatHistory`: Array of user messages
- `expandedAgents`: Which agent cards are expanded
- `country`: Selected country for analysis

**Key Methods:**
- `handleQuery()`: Send query to backend
- `handleSaveChat()`: Save conversation
- `handleDownloadReport()`: Download report file
- `toggleAgent()`: Expand/collapse agent card

---

### QueryInput.tsx
**Component for entering research queries.**

**Props:**
- `onSubmit`: Callback when query is submitted
- `loading`: Disable input during API call
- `country`: Current country selection

**Features:**
- Main search input with icon buttons
- Advanced options toggle for molecule/indication
- Disabled state during loading

---

### SynthesisCard.tsx
**Displays master agent synthesis and summary.**

**Props:**
- `synthesis`: SynthesisResult from API
- `query`: Original user query
- `onSave`: Save chat callback
- `onDownload`: Download report callback

**Sections:**
- Query display
- Natural language summary
- Key points (numbered list)
- Strategic implications
- Next steps

---

### AgentOutputCard.tsx
**Collapsible card for each worker agent output.**

**Props:**
- `agent`: AgentOutput object
- `isExpanded`: Whether card is expanded
- `onToggle`: Callback to toggle expansion

**Features:**
- Agent-specific icon and color
- Status indicator
- Expandable data display
- Error message display

**Agent Icons & Colors:**
- IQVIA: 📊 Blue
- Patent: 📜 Purple
- Clinical: 🧬 Green
- EXIM: 📦 Orange
- Web: 🔍 Pink
- Internal: 🔐 Gray

---

### ReportPreview.tsx
**Shows innovation story report with all sections.**

**Props:**
- `report`: ReportData object
- `onDownload`: Download callback

**Sections:**
- Executive summary
- All agent analysis sections
- Risk assessment
- Strategic recommendation

---

### Sidebar.tsx
**Side navigation with saved chats and wishlist.**

**Props:**
- `savedChats`: Array of saved conversations
- `onSelectChat`: Callback when selecting saved chat

**Features:**
- Saved chats list
- Wishlist items
- Footer with version info

---

## Styling

### Color Palette
```
Primary:       #0f172a (Dark slate)
Secondary:     #1e293b (Medium slate)
Tertiary:      #334155 (Light slate)
Accent:        #3b82f6 (Blue)
Success:       #10b981 (Green)
Warning:       #f59e0b (Amber)
Error:         #ef4444 (Red)
Text Primary:  #f1f5f9 (Light)
Text Secondary:#cbd5e1 (Gray)
Border:        #475569 (Border gray)
```

### Responsive Design
- Desktop: Full layout with sidebar
- Tablet: Hidden sidebar, toggleable
- Mobile: Sidebar hidden by default

---

## API Integration

### queryAPI Service

Located in `src/services/api.ts`

**Methods:**

```typescript
// Main query
queryAPI.query(request: QueryRequest): Promise<QueryResponse>

// Get chat history
queryAPI.getChatHistory(limit?: number): Promise<any[]>

// Save conversation
queryAPI.saveChat(chatId: string, title: string): Promise<any>

// Get agent status
queryAPI.getAgentStatus(): Promise<any>

// Download report
queryAPI.downloadReport(reportId: string): Promise<any>
```

### Error Handling

- Try-catch blocks in all API calls
- User-friendly error messages
- Graceful degradation

---

## Data Flow

```
User Query
    ↓
QueryInput Component
    ↓
handleQuery() function
    ↓
queryAPI.query() HTTP POST
    ↓
Backend /query endpoint
    ↓
Master Orchestrator
    ↓
7 Parallel Agents
    ↓
Aggregation & Synthesis
    ↓
Report Generation
    ↓
QueryResponse JSON
    ↓
App Component State Update
    ↓
Re-render with:
  - SynthesisCard
  - AgentOutputCards (x6)
  - ReportPreview
  - FollowupPills
```

---

## Performance Optimization

### Current
- Lazy loading of report sections
- Collapsible agent cards (no render of hidden content)
- Memoization opportunities

### Future
- Code splitting by route
- Image optimization
- API response caching
- Virtual scrolling for large lists

---

## Accessibility

- Semantic HTML
- ARIA labels on buttons
- Keyboard navigation support
- High contrast theme

---

## Browser Support

- Chrome/Edge: Latest 2 versions
- Firefox: Latest 2 versions
- Safari: Latest 2 versions
- Mobile: iOS Safari 12+, Chrome Mobile

---

## Deployment

### Build Output
```bash
npm run build
# Creates: dist/
```

### Serve Static Files
```bash
# Using any static server
python -m http.server 8000 -d dist/
```

### Docker Deployment
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json .
RUN npm ci
COPY . .
RUN npm run build
EXPOSE 5173
CMD ["npm", "run", "preview"]
```

---

## Environment Variables

Create `.env` file:
```
VITE_API_URL=http://localhost:8000
VITE_API_TIMEOUT=30000
```

---

## Common Issues

### CORS Errors
- Ensure backend runs on `localhost:8000`
- Check `vite.config.ts` proxy settings

### Blank Page After Build
- Check `index.html` paths
- Verify build output in `dist/`

### Styles Not Loading
- Clear browser cache
- Rebuild with `npm run build`

### Components Not Updating
- Check React DevTools
- Verify state updates in App.tsx

---

## Future Enhancements

1. **Visualization**
   - Market charts and graphs
   - Pipeline timelines
   - Competitive matrices

2. **Intelligence**
   - Real-time data streaming
   - Voice input for queries
   - Export to PDF/Word

3. **Collaboration**
   - Share reports with team
   - Comments and annotations
   - Version history

4. **Customization**
   - User preferences
   - Custom templates
   - White-label support

---

## Support

For frontend issues, check:
1. Browser console for errors
2. Network tab for API failures
3. Backend logs for server issues

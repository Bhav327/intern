import { AuthProvider, useAuth } from './context/AuthContext.jsx'
import Topbar from './components/Topbar.jsx'
import Login from './pages/Login.jsx'
import Dashboard from './pages/Dashboard.jsx'
function AppBody(){const {user,login,register,logout}=useAuth();return user?<><Topbar user={user} onLogout={logout}/><Dashboard/></>:<Login onLogin={login} onRegister={register}/>}
export default function App(){return <AuthProvider><AppBody/></AuthProvider>}

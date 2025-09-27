// React import not needed in modern React
import {Button} from '../components/Button'
import {Card} from '../components/Card'
export default function HomePage(){function becomeGuest(){alert('Заявка на участие — в разработке')}return(<div className="app-shell px-4 py-6"><div className="mx-auto w-full max-w-md space-y-4"><div className="text-center"><h1 className="text-2xl font-semibold text-slate-900">Островок</h1><p className="text-slate-600">Программа «Секретный гость»</p></div><Card className="text-center space-y-3"><p className="text-slate-700">Помогайте улучшать качество отелей и получайте скидки или бесплатное проживание.</p><Button full onClick={becomeGuest}>Стать секретным гостем</Button></Card></div></div>)}

export default function LoadingSpinner({ size = 'md', label = 'Loading...' }) {
  const cls = size === 'sm' ? 'spinner spinner-sm' : size === 'lg' ? 'spinner spinner-lg' : 'spinner'
  return (
    <div className="flex flex-col items-center justify-center py-12 gap-3">
      <div className={cls} />
      {label && <p className="text-sm text-white/55 font-medium">{label}</p>}
    </div>
  )
}

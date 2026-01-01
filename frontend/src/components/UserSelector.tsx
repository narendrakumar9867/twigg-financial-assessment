import type { User } from "../types";

interface Props {
    users: User[];
    selectedUser: string;
    loading: boolean;
    onSelectUser: (userId: string) => void;
}

export default function UserSelector({ users, selectedUser, loading, onSelectUser }: Props) {
    return (
        <div>
            Select User:
            <select 
                value={selectedUser} 
                onChange={(e) => onSelectUser(e.target.value)}
                disabled={loading}
                style={{ padding: '8px', marginTop: '5px', width: '300px' }}
            >
                <option value="">-- Select User --</option>
                {users.map((user) => (
                    <option key={user.id} value={user.id}>
                        {user.name}
                    </option>
                ))}
            </select>
        </div>
    );
}
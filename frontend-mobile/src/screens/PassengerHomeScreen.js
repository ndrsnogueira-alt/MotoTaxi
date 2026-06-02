import { View, Text, ScrollView, TouchableOpacity } from 'react-native';

export default function PassengerHomeScreen() {
  return (
    <View style={{ flex: 1, padding: 20, backgroundColor: '#f5f5f5' }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 20 }}>
        MotoTaxi - Pasajero
      </Text>
      
      <View style={{ backgroundColor: '#fff', padding: 15, borderRadius: 10, marginBottom: 15 }}>
        <Text style={{ fontSize: 16, fontWeight: 'bold', marginBottom: 10 }}>Solicitar Viaje</Text>
        <TouchableOpacity style={{ backgroundColor: '#007AFF', padding: 12, borderRadius: 8 }}>
          <Text style={{ color: '#fff', textAlign: 'center', fontWeight: 'bold' }}>
            Solicitar Viaje
          </Text>
        </TouchableOpacity>
      </View>
    </View>
  );
}
